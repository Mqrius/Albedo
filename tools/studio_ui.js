/* Albedo Triadic Studio UI — live joint attention, phrase highlights, voice notes, SSE sync */
(function () {
  const A = window.ALBEDO;
  if (!A) return;

  let annotations = [];
  let focusState = { mars: null, agent: null };
  let trayFilter = "open";
  let sseConnected = false;
  let activeComposer = null; // { targetId, targetType, quote, autoRecord }
  let pendingSelection = null; // { quote, targetId, targetType }

  const esc = (s) => String(s ?? "")
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

  function relTime(iso) {
    if (!iso) return "";
    const diff = Math.max(0, (Date.now() - Date.parse(iso)) / 1000);
    if (diff < 60) return "just now";
    if (diff < 3600) return `${Math.floor(diff / 60)}m ago`;
    if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`;
    return `${Math.floor(diff / 86400)}d ago`;
  }

  function targetLabel(targetId) {
    if (!targetId) return "Whole map (general)";
    if (A.nodeById[targetId]) return A.nodeById[targetId].title;
    if (A.linkById[targetId]) {
      const l = A.linkById[targetId];
      return `${l.source.title} ↔ ${l.target.title}`;
    }
    return targetId;
  }

  // Toast notification
  const toastEl = document.createElement("div");
  toastEl.className = "st-toast";
  document.body.appendChild(toastEl);
  let toastTimer = null;
  function showToast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add("on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("on"), 2200);
  }

  // API helpers
  async function api(method, path, body) {
    const opts = { method, headers: {} };
    if (body !== undefined) {
      opts.headers["Content-Type"] = "application/json";
      opts.body = JSON.stringify(body);
    }
    const res = await fetch(path, opts);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  }

  async function uploadAudioBlob(blob) {
    const res = await fetch("/api/audio", {
      method: "POST",
      headers: { "Content-Type": blob.type || "audio/webm" },
      body: blob,
    });
    if (!res.ok) throw new Error(`Audio upload failed (${res.status})`);
    return res.json();
  }

  // ---------------------------------------------------------------------------
  // Voice recorder widget (MediaRecorder + optional Web Speech live transcript)
  // ---------------------------------------------------------------------------
  function makeVoiceController(onChange) {
    let recorder = null;
    let stream = null;
    let chunks = [];
    let speech = null;
    let startedAt = 0;
    let tick = null;
    const state = { recording: false, blob: null, previewUrl: "", transcript: "", elapsed: 0, error: "" };

    function stopStream() {
      if (stream) { stream.getTracks().forEach(t => t.stop()); stream = null; }
      clearInterval(tick);
      if (speech) { try { speech.stop(); } catch (_) {} speech = null; }
    }

    function pickAudioFile() {
      const inp = document.createElement("input");
      inp.type = "file";
      inp.accept = "audio/*";
      inp.setAttribute("capture", "microphone");
      inp.onchange = () => {
        const f = inp.files && inp.files[0];
        if (!f) return;
        state.blob = f;
        if (state.previewUrl) URL.revokeObjectURL(state.previewUrl);
        state.previewUrl = URL.createObjectURL(f);
        state.error = "";
        onChange(state);
      };
      inp.click();
    }

    async function start() {
      state.error = "";
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        // Plain HTTP on mobile LAN blocks MediaRecorder; fall back to native mic capture/upload
        pickAudioFile();
        return;
      }
      try {
        stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      } catch (err) {
        state.error = `Mic denied: ${err.message || err}`;
        onChange(state);
        return;
      }
      chunks = [];
      const mime = MediaRecorder.isTypeSupported("audio/webm;codecs=opus")
        ? "audio/webm;codecs=opus"
        : (MediaRecorder.isTypeSupported("audio/webm") ? "audio/webm" : "");
      recorder = mime ? new MediaRecorder(stream, { mimeType: mime }) : new MediaRecorder(stream);
      recorder.ondataavailable = (e) => { if (e.data && e.data.size > 0) chunks.push(e.data); };
      recorder.onstop = () => {
        if (chunks.length) {
          state.blob = new Blob(chunks, { type: recorder.mimeType || "audio/webm" });
          if (state.previewUrl) URL.revokeObjectURL(state.previewUrl);
          state.previewUrl = URL.createObjectURL(state.blob);
        }
        state.recording = false;
        stopStream();
        onChange(state);
      };
      recorder.start(250);
      state.recording = true;
      startedAt = Date.now();
      state.elapsed = 0;
      tick = setInterval(() => {
        state.elapsed = Math.floor((Date.now() - startedAt) / 1000);
        onChange(state);
      }, 300);

      // Optional browser live speech-to-text preview (graceful fallback if unavailable)
      const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (SR) {
        try {
          speech = new SR();
          speech.continuous = true;
          speech.interimResults = true;
          speech.lang = navigator.language || "en-US";
          let finalized = state.transcript ? state.transcript + " " : "";
          speech.onresult = (ev) => {
            let interim = "";
            for (let i = ev.resultIndex; i < ev.results.length; i++) {
              const t = ev.results[i][0].transcript;
              if (ev.results[i].isFinal) finalized += t.trim() + " ";
              else interim += t;
            }
            state.transcript = (finalized + interim).trim();
            onChange(state);
          };
          speech.onerror = () => {};
          speech.start();
        } catch (_) {}
      }
      onChange(state);
    }

    function stop() {
      if (recorder && state.recording) {
        try { recorder.stop(); } catch (_) { stopStream(); state.recording = false; onChange(state); }
      }
    }

    function clear() {
      stop();
      if (state.previewUrl) URL.revokeObjectURL(state.previewUrl);
      state.blob = null;
      state.previewUrl = "";
      state.transcript = "";
      state.elapsed = 0;
      state.error = "";
      onChange(state);
    }

    return { state, start, stop, clear };
  }

  // ---------------------------------------------------------------------------
  // Top-bar Studio button + live Agent focus chip + Left Shared Notes Tray
  // ---------------------------------------------------------------------------
  const ctl = document.querySelector(".ctl");
  const studioBtn = document.createElement("button");
  studioBtn.type = "button";
  studioBtn.className = "st-ctl-btn";
  studioBtn.id = "st-tray-btn";
  studioBtn.setAttribute("aria-pressed", "false");
  studioBtn.title = "Open shared triadic Studio notes & voice notes";
  studioBtn.innerHTML = `<span class="st-live-dot off" id="st-dot"></span><span>Studio</span><span id="st-open-cnt"></span>`;
  if (ctl) ctl.insertBefore(studioBtn, ctl.firstChild);

  const agentChip = document.createElement("button");
  agentChip.type = "button";
  agentChip.className = "st-agent-chip";
  agentChip.title = "Jump to where Neon is pointing";
  agentChip.innerHTML = `<span class="st-agent-pulse"></span><span id="st-agent-lbl"></span>`;
  A.stage.appendChild(agentChip);

  agentChip.onclick = () => {
    const af = focusState.agent;
    if (!af || !af.id) return;
    jumpToTarget(af.id, af.quote || "");
  };

  // Left slide-over Shared Notes Tray
  const tray = document.createElement("aside");
  tray.className = "st-tray";
  tray.innerHTML = `
    <div class="st-tray-head">
      <h3>Shared Studio Notes</h3>
      <button type="button" class="closebtn" id="st-tray-close" aria-label="Close">&times;</button>
    </div>
    <div class="st-tray-filters" id="st-filters">
      <button type="button" data-f="open" aria-pressed="true">Open</button>
      <button type="button" data-f="all" aria-pressed="false">All</button>
      <button type="button" data-f="mars" aria-pressed="false">Mars</button>
      <button type="button" data-f="agent" aria-pressed="false">Neon</button>
      <button type="button" data-f="resolved" aria-pressed="false">Resolved</button>
    </div>
    <div class="st-tray-list" id="st-tray-list"></div>
    <div class="st-tray-foot">
      <button type="button" class="st-mini-btn" id="st-general-btn">+ General note</button>
      <button type="button" class="st-mini-btn" id="st-copy-open">Copy open notes</button>
    </div>
  `;
  A.stage.appendChild(tray);

  function toggleTray(force) {
    const open = force !== undefined ? force : !tray.classList.contains("open");
    tray.classList.toggle("open", open);
    studioBtn.setAttribute("aria-pressed", String(open));
  }
  studioBtn.onclick = () => toggleTray();
  tray.querySelector("#st-tray-close").onclick = () => toggleTray(false);

  tray.querySelectorAll("#st-filters button").forEach(btn => {
    btn.onclick = () => {
      trayFilter = btn.dataset.f;
      tray.querySelectorAll("#st-filters button").forEach(b => b.setAttribute("aria-pressed", String(b === btn)));
      renderTray();
    };
  });

  tray.querySelector("#st-general-btn").onclick = () => {
    activeComposer = { targetId: "", targetType: "general", quote: "", autoRecord: false };
    renderTray();
  };

  tray.querySelector("#st-copy-open").onclick = async () => {
    const openItems = annotations.filter(a => a.status === "open");
    const lines = openItems.map(a => {
      const head = `- **[${a.author}]** on \`${a.targetId || "general"}\` (${targetLabel(a.targetId)})`;
      const q = a.quote ? `\n  > "${a.quote}"` : "";
      const txt = a.text ? `\n  ${a.text}` : "";
      const aud = a.audioPath ? `\n  Voice: \`${a.audioPath}\`${a.transcript ? ` — "${a.transcript}"` : ""}` : "";
      const reps = (a.replies || []).map(r => `\n  - *${r.author}:* ${r.text || "(voice)"}`).join("");
      return head + q + txt + aud + reps;
    });
    const out = lines.length ? lines.join("\n") : "(No open studio notes)";
    try {
      await navigator.clipboard.writeText(out);
      showToast(`Copied ${openItems.length} open notes`);
    } catch {
      showToast("Copy failed");
    }
  };

  function jumpToTarget(targetId, quoteToFlash, annIdToFlash) {
    if (!targetId) {
      toggleTray(true);
      return;
    }
    if (targetId.startsWith("L:") && A.linkById[targetId]) {
      A.openLink(targetId);
    } else if (A.nodeById[targetId]) {
      A.openNode(targetId);
    }
    setTimeout(() => {
      if (annIdToFlash) {
        const card = A.drawer.querySelector(`[data-ann-card="${CSS.escape(annIdToFlash)}"]`);
        if (card) {
          card.scrollIntoView({ behavior: "smooth", block: "center" });
          card.classList.add("st-flash");
          setTimeout(() => card.classList.remove("st-flash"), 1400);
        }
      }
      if (quoteToFlash) {
        const mark = [...A.drawer.querySelectorAll("mark.st-hl")].find(m => m.textContent.trim() === quoteToFlash.trim());
        if (mark) {
          mark.scrollIntoView({ behavior: "smooth", block: "center" });
          mark.classList.add("st-flash");
          setTimeout(() => mark.classList.remove("st-flash"), 1500);
        }
      }
    }, 60);
  }

  // ---------------------------------------------------------------------------
  // 3D Map SVG badges & live Agent attention ring
  // ---------------------------------------------------------------------------
  const NS = "http://www.w3.org/2000/svg";
  const gStudio = document.createElementNS(NS, "g");
  gStudio.setAttribute("class", "studio-layer");
  A.svg.appendChild(gStudio);

  function svgEl(tag, attrs = {}) {
    const el = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
    return el;
  }

  let badgeEls = new Map();
  const agentRingG = svgEl("g", { style: "display:none;pointer-events:none;" });
  const agentRing = svgEl("circle", { class: "st-agent-ring", r: 22 });
  agentRingG.appendChild(agentRing);
  gStudio.appendChild(agentRingG);

  function rebuildMapBadges() {
    for (const el of badgeEls.values()) el.remove();
    badgeEls.clear();

    const byNode = new Map();
    for (const a of annotations) {
      if (a.status !== "open" || !a.targetId || a.targetId.startsWith("L:")) continue;
      if (!byNode.has(a.targetId)) byNode.set(a.targetId, { mars: 0, agent: 0 });
      const b = byNode.get(a.targetId);
      if (a.author === "agent") b.agent++;
      else b.mars++;
    }

    for (const [nid, cnt] of byNode.entries()) {
      const total = cnt.mars + cnt.agent;
      const g = svgEl("g", { class: "st-svg-badge", "data-badge-node": nid });
      const fill = cnt.agent > 0 && cnt.mars === 0 ? "var(--st-agent)" : "var(--st-mars)";
      const w = total >= 10 ? 22 : 17;
      g.appendChild(svgEl("rect", { x: -w / 2, y: -8.5, width: w, height: 17, rx: 8.5, fill }));
      const txt = svgEl("text", { x: 0, y: 0.5 });
      txt.textContent = String(total);
      g.appendChild(txt);
      g.addEventListener("pointerdown", (ev) => {
        ev.stopPropagation();
        jumpToTarget(nid);
      });
      gStudio.appendChild(g);
      badgeEls.set(nid, g);
    }
    positionStudioOverlay();
  }

  function positionStudioOverlay() {
    const nEls = A.getNodeEls();
    for (const [nid, g] of badgeEls.entries()) {
      const rec = nEls.get(nid);
      if (!rec) { g.style.display = "none"; continue; }
      g.style.display = "";
      const n = rec.data;
      g.setAttribute("transform", `translate(${(n.sx + 13).toFixed(1)},${(n.sy - 13).toFixed(1)})`);
    }

    const af = focusState.agent;
    const rec = af && af.id && !af.id.startsWith("L:") ? nEls.get(af.id) : null;
    if (rec) {
      const n = rec.data;
      agentRingG.style.display = "";
      agentRingG.setAttribute("transform", `translate(${n.sx.toFixed(1)},${n.sy.toFixed(1)})`);
    } else {
      agentRingG.style.display = "none";
    }
  }

  A.onPositions(positionStudioOverlay);

  // ---------------------------------------------------------------------------
  // Floating text-selection popover inside drawer .md
  // ---------------------------------------------------------------------------
  const selPop = document.createElement("div");
  selPop.className = "st-sel-pop";
  selPop.innerHTML = `
    <button type="button" id="st-pop-note">+ Note on phrase</button>
    <button type="button" class="st-voice-btn" id="st-pop-voice">&#127908; Voice</button>
  `;
  document.body.appendChild(selPop);

  function hideSelPop() { selPop.classList.remove("open"); }

  function checkSelection() {
    const sel = window.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) { hideSelPop(); return; }
    const text = sel.toString().replace(/\s+/g, " ").trim();
    if (text.length < 2 || text.length > 360) { hideSelPop(); return; }
    const md = A.drawer.querySelector(".md");
    if (!md) { hideSelPop(); return; }
    const range = sel.getRangeAt(0);
    if (!md.contains(range.commonAncestorContainer)) { hideSelPop(); return; }

    const st = A.getState();
    const targetId = st.selectedId || st.selectedLinkId;
    if (!targetId) { hideSelPop(); return; }

    pendingSelection = {
      quote: text,
      targetId,
      targetType: "quote",
    };
    const rect = range.getBoundingClientRect();
    selPop.style.left = `${Math.max(12, Math.min(window.innerWidth - 230, rect.left + rect.width / 2 - 95))}px`;
    selPop.style.top = `${Math.max(12, rect.top - 42)}px`;
    selPop.classList.add("open");
  }

  A.drawer.addEventListener("pointerup", () => setTimeout(checkSelection, 10));
  A.drawer.addEventListener("keyup", () => setTimeout(checkSelection, 10));
  let selDebounce = null;
  document.addEventListener("selectionchange", () => {
    clearTimeout(selDebounce);
    selDebounce = setTimeout(checkSelection, 220);
  });
  document.addEventListener("pointerdown", (ev) => {
    if (!selPop.contains(ev.target)) hideSelPop();
  });

  selPop.querySelector("#st-pop-note").onclick = () => {
    if (!pendingSelection) return;
    activeComposer = { ...pendingSelection, autoRecord: false };
    hideSelPop();
    window.getSelection()?.removeAllRanges();
    renderDrawerNotes();
  };
  selPop.querySelector("#st-pop-voice").onclick = () => {
    if (!pendingSelection) return;
    activeComposer = { ...pendingSelection, autoRecord: true };
    hideSelPop();
    window.getSelection()?.removeAllRanges();
    renderDrawerNotes();
  };

  // ---------------------------------------------------------------------------
  // Inline phrase highlighting inside .md via safe TextNode walking
  // ---------------------------------------------------------------------------
  function applyInlineHighlights(mdEl, items) {
    // Strip existing marks first if re-rendering
    mdEl.querySelectorAll("mark.st-hl").forEach(m => {
      const parent = m.parentNode;
      while (m.firstChild) parent.insertBefore(m.firstChild, m);
      parent.removeChild(m);
      parent.normalize();
    });

    const quoted = items.filter(a => a.quote && a.quote.length >= 2);
    // Open notes first so they win overlapping matches
    quoted.sort((a, b) => (a.status === "open" ? 0 : 1) - (b.status === "open" ? 0 : 1));

    for (const ann of quoted) {
      const needle = ann.quote.replace(/\s+/g, " ").trim();
      if (!needle) continue;
      highlightFirstMatch(mdEl, needle, ann);
    }
  }

  function highlightFirstMatch(root, needle, ann) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
        if (node.parentElement && node.parentElement.closest("mark.st-hl")) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      },
    });
    const textNodes = [];
    let n;
    while ((n = walker.nextNode())) textNodes.push(n);

    // 1. Fast single-node match
    for (const tn of textNodes) {
      const idx = tn.nodeValue.indexOf(needle);
      if (idx !== -1) {
        wrapRange(tn, idx, tn, idx + needle.length, ann);
        return;
      }
    }

    // 2. Cross-node whitespace-normalized match (handles inline <strong>/<em> inside a phrase)
    let full = "";
    const map = [];
    for (const tn of textNodes) {
      const s = tn.nodeValue;
      for (let i = 0; i < s.length; i++) {
        const ch = /\s/.test(s[i]) ? " " : s[i];
        if (ch === " " && full.endsWith(" ")) continue;
        full += ch;
        map.push({ node: tn, offset: i });
      }
    }
    const idx = full.indexOf(needle);
    if (idx === -1) return;
    const start = map[idx];
    const end = map[idx + needle.length - 1];
    if (start && end && start.node === end.node) {
      wrapRange(start.node, start.offset, end.node, end.offset + 1, ann);
    } else if (start && end) {
      // Highlight just the first node segment cleanly if spanning element tags
      wrapRange(start.node, start.offset, start.node, start.node.nodeValue.length, ann);
    }
  }

  function wrapRange(startNode, startOff, endNode, endOff, ann) {
    try {
      const r = document.createRange();
      r.setStart(startNode, startOff);
      r.setEnd(endNode, endOff);
      const mark = document.createElement("mark");
      mark.className = `st-hl ${ann.author === "agent" ? "st-agent" : "st-mars"} ${ann.status === "resolved" ? "st-resolved" : ""}`;
      mark.dataset.annId = ann.id;
      mark.title = `${ann.author === "agent" ? "Neon" : "Mars"}: ${ann.text || ann.transcript || "(voice note)"}`;
      r.surroundContents(mark);
      mark.onclick = (ev) => {
        ev.stopPropagation();
        const card = A.drawer.querySelector(`[data-ann-card="${CSS.escape(ann.id)}"]`);
        if (card) {
          card.scrollIntoView({ behavior: "smooth", block: "center" });
          card.classList.add("st-flash");
          setTimeout(() => card.classList.remove("st-flash"), 1400);
        }
      };
    } catch (_) {}
  }

  // ---------------------------------------------------------------------------
  // Reusable inline composer (text + voice note)
  // ---------------------------------------------------------------------------
  function buildComposer(cfg, onCancel, onDone) {
    const box = document.createElement("div");
    box.className = "st-composer";
    let quote = cfg.quote || "";

    const render = () => {
      box.innerHTML = `
        ${quote ? `<div class="st-quote-chip"><span>"${esc(quote)}"</span><button type="button" id="st-clr-q" title="Remove quote">&times;</button></div>` : ""}
        <textarea id="st-txt" placeholder="Leave a note, hunch, phrasing tweak, or record a voice note…"></textarea>
        <div id="st-aud-slot"></div>
        <div class="st-comp-row">
          <div style="display:flex;gap:0.35rem;align-items:center;">
            <button type="button" class="st-mini-btn rec" id="st-rec-btn">&#127908; Record voice</button>
            <span class="st-rec-status" id="st-rec-st"></span>
          </div>
          <div style="display:flex;gap:0.35rem;">
            <button type="button" class="st-mini-btn" id="st-cancel">Cancel</button>
            <button type="button" class="st-mini-btn primary" id="st-post">Pin note</button>
          </div>
        </div>
      `;
    };
    render();

    const txtEl = box.querySelector("#st-txt");
    const recBtn = box.querySelector("#st-rec-btn");
    const recSt = box.querySelector("#st-rec-st");
    const audSlot = box.querySelector("#st-aud-slot");
    const clrQ = box.querySelector("#st-clr-q");
    if (clrQ) clrQ.onclick = () => { quote = ""; clrQ.parentElement.remove(); };

    const voice = makeVoiceController((vs) => {
      if (vs.recording) {
        recBtn.classList.add("active");
        recBtn.textContent = "■ Stop";
        const mm = Math.floor(vs.elapsed / 60);
        const ss = String(vs.elapsed % 60).padStart(2, "0");
        recSt.textContent = `REC ${mm}:${ss}`;
      } else {
        recBtn.classList.remove("active");
        recBtn.innerHTML = vs.blob ? "&#127908; Re-record" : "&#127908; Record voice";
        recSt.textContent = vs.error || (vs.blob ? "Voice ready" : "");
      }
      if (vs.previewUrl || vs.transcript) {
        audSlot.innerHTML =
          (vs.previewUrl ? `<audio class="st-audio-preview" controls src="${vs.previewUrl}"></audio>` : "") +
          (vs.transcript ? `<div class="st-transcript-box">Transcript: ${esc(vs.transcript)}</div>` : "");
      } else {
        audSlot.innerHTML = "";
      }
    });

    recBtn.onclick = () => {
      if (voice.state.recording) voice.stop();
      else voice.start();
    };

    box.querySelector("#st-cancel").onclick = () => {
      voice.clear();
      onCancel();
    };

    async function submit() {
      if (voice.state.recording) voice.stop();
      const text = txtEl.value.trim();
      const transcript = voice.state.transcript.trim();
      if (!text && !voice.state.blob) {
        txtEl.focus();
        return;
      }
      const postBtn = box.querySelector("#st-post");
      postBtn.disabled = true;
      postBtn.textContent = "Saving…";
      try {
        let audioUrl = "", audioPath = "";
        if (voice.state.blob) {
          const up = await uploadAudioBlob(voice.state.blob);
          audioUrl = up.audioUrl;
          audioPath = up.audioPath;
        }
        await api("POST", "/api/annotations", {
          targetId: cfg.targetId || "",
          targetType: quote ? "quote" : (cfg.targetType || ""),
          quote,
          author: "mars",
          text,
          audioUrl,
          audioPath,
          transcript,
        });
        voice.clear();
        onDone();
      } catch (err) {
        showToast(`Save failed: ${err.message}`);
        postBtn.disabled = false;
        postBtn.textContent = "Pin note";
      }
    }

    box.querySelector("#st-post").onclick = submit;
    txtEl.addEventListener("keydown", (ev) => {
      if ((ev.metaKey || ev.ctrlKey) && ev.key === "Enter") { ev.preventDefault(); submit(); }
    });

    if (cfg.autoRecord) setTimeout(() => voice.start(), 40);
    else setTimeout(() => txtEl.focus(), 30);

    return box;
  }

  // ---------------------------------------------------------------------------
  // Render per-node / per-link Studio Notes inside Drawer
  // ---------------------------------------------------------------------------
  function buildCard(ann) {
    const card = document.createElement("div");
    card.className = `st-card ${ann.author === "agent" ? "st-agent" : "st-mars"} ${ann.status === "resolved" ? "st-resolved" : ""}`;
    card.dataset.annCard = ann.id;

    const authorName = ann.author === "agent" ? "Neon" : "Mars";
    const repliesHtml = (ann.replies || []).map(r => `
      <div class="st-reply ${r.author === "agent" ? "agent" : "mars"}">
        <span class="st-author ${r.author === "agent" ? "agent" : ""}">${r.author === "agent" ? "Neon" : "Mars"}</span>
        <span class="st-time">${esc(relTime(r.createdAt))}</span>
        ${r.text ? `<div style="margin-top:0.2rem;white-space:pre-wrap;">${esc(r.text)}</div>` : ""}
        ${r.audioUrl ? `<audio controls preload="metadata" src="${esc(r.audioUrl)}"></audio>` : ""}
        ${r.transcript ? `<div class="st-transcript-box">${esc(r.transcript)}</div>` : ""}
      </div>
    `).join("");

    card.innerHTML = `
      <div class="st-card-head">
        <div style="display:flex;align-items:center;gap:0.4rem;">
          <span class="st-author ${ann.author === "agent" ? "agent" : ""}">${authorName}</span>
          <span class="st-time">${esc(relTime(ann.createdAt))}</span>
        </div>
        <div class="st-card-tools">
          <button type="button" data-act="toggle">${ann.status === "resolved" ? "Reopen" : "Resolve"}</button>
          <button type="button" data-act="delete" title="Delete">&times;</button>
        </div>
      </div>
      ${ann.quote ? `<div class="st-quote-chip ${ann.author === "agent" ? "st-agent" : ""}" style="cursor:pointer;" data-act="flash-q"><span>"${esc(ann.quote)}"</span></div>` : ""}
      ${ann.text ? `<div class="st-card-body">${esc(ann.text)}</div>` : ""}
      ${ann.suggestion ? `<div class="st-suggest"><strong>Suggested phrasing</strong>${esc(ann.suggestion)}</div>` : ""}
      ${ann.audioUrl ? `<audio controls preload="metadata" src="${esc(ann.audioUrl)}"></audio>` : ""}
      ${ann.transcript ? `<div class="st-transcript-box">Transcript: ${esc(ann.transcript)}</div>` : ""}
      ${repliesHtml ? `<div class="st-replies">${repliesHtml}</div>` : ""}
      <form class="st-reply-form">
        <textarea rows="2" placeholder="Reply… (Ctrl+Enter to send)"></textarea>
        <div class="st-reply-actions">
          <button type="button" class="st-mini-btn rec" data-act="voice-rep" title="Record voice reply">&#127908; Voice</button>
          <button type="submit" class="st-mini-btn primary">Send</button>
        </div>
      </form>
      <div class="st-rep-aud"></div>
    `;

    card.querySelector('[data-act="toggle"]').onclick = async () => {
      const next = ann.status === "resolved" ? "open" : "resolved";
      await api("PATCH", `/api/annotations/${ann.id}`, { status: next });
    };
    card.querySelector('[data-act="delete"]').onclick = async () => {
      await api("DELETE", `/api/annotations/${ann.id}`);
    };
    const fq = card.querySelector('[data-act="flash-q"]');
    if (fq) {
      fq.onclick = () => {
        const mark = A.drawer.querySelector(`mark.st-hl[data-ann-id="${CSS.escape(ann.id)}"]`);
        if (mark) {
          mark.scrollIntoView({ behavior: "smooth", block: "center" });
          mark.classList.add("st-flash");
          setTimeout(() => mark.classList.remove("st-flash"), 1400);
        }
      };
    }

    const repForm = card.querySelector(".st-reply-form");
    const repIn = repForm.querySelector("textarea");
    const repVoiceBtn = repForm.querySelector('[data-act="voice-rep"]');
    const repAudSlot = card.querySelector(".st-rep-aud");

    const autoGrow = () => {
      repIn.style.height = "auto";
      repIn.style.height = Math.min(220, Math.max(60, repIn.scrollHeight)) + "px";
    };
    repIn.addEventListener("input", autoGrow);
    repIn.addEventListener("keydown", (ev) => {
      if ((ev.metaKey || ev.ctrlKey) && ev.key === "Enter") {
        ev.preventDefault();
        repForm.requestSubmit();
      }
    });

    const repVoice = makeVoiceController((vs) => {
      if (vs.recording) {
        repVoiceBtn.classList.add("active");
        repVoiceBtn.textContent = "■ Stop";
      } else {
        repVoiceBtn.classList.remove("active");
        repVoiceBtn.innerHTML = "&#127908; Voice";
      }
      if (vs.previewUrl || vs.transcript) {
        repAudSlot.innerHTML =
          (vs.previewUrl ? `<audio class="st-audio-preview" controls src="${vs.previewUrl}"></audio>` : "") +
          (vs.transcript ? `<div class="st-transcript-box">${esc(vs.transcript)}</div>` : "");
      } else {
        repAudSlot.innerHTML = "";
      }
    });

    repVoiceBtn.onclick = () => {
      if (repVoice.state.recording) repVoice.stop();
      else repVoice.start();
    };

    repForm.onsubmit = async (ev) => {
      ev.preventDefault();
      if (repVoice.state.recording) repVoice.stop();
      const text = repIn.value.trim();
      if (!text && !repVoice.state.blob) return;
      let audioUrl = "", audioPath = "";
      if (repVoice.state.blob) {
        const up = await uploadAudioBlob(repVoice.state.blob);
        audioUrl = up.audioUrl;
        audioPath = up.audioPath;
      }
      await api("POST", `/api/annotations/${ann.id}/reply`, {
        author: "mars",
        text,
        audioUrl,
        audioPath,
        transcript: repVoice.state.transcript.trim(),
      });
      repIn.value = "";
      repVoice.clear();
    };

    return card;
  }

  function renderDrawerNotes(opts = {}) {
    const st = A.getState();
    const targetId = st.selectedId || st.selectedLinkId;
    if (!targetId) return;

    const md = A.drawer.querySelector(".md");
    const items = annotations.filter(a => a.targetId === targetId);
    if (md) applyInlineHighlights(md, items);

    let sec = A.drawer.querySelector("#st-drawer-sec");
    // Preserve any active composer DOM node AND any in-progress reply text/focus/cursor!
    const existingComp = opts.preserveComposer ? A.drawer.querySelector("#st-drawer-comp .st-composer") : null;
    const savedReplies = new Map();
    let focusedInfo = null;
    if (opts.preserveComposer && sec) {
      const active = document.activeElement;
      if (existingComp && active && existingComp.contains(active)) {
        focusedInfo = { kind: "composer", el: active, start: active.selectionStart, end: active.selectionEnd };
      }
      sec.querySelectorAll(".st-card[data-ann-card]").forEach(card => {
        const aid = card.dataset.annCard;
        const inp = card.querySelector(".st-reply-form textarea");
        if (!inp) return;
        if (inp.value) savedReplies.set(aid, inp.value);
        if (active === inp) {
          focusedInfo = { kind: "reply", annId: aid, start: inp.selectionStart, end: inp.selectionEnd };
        }
      });
    }
    if (!sec) {
      sec = document.createElement("div");
      sec.className = "st-section";
      sec.id = "st-drawer-sec";
      const conn = A.drawer.querySelector(".conn-section");
      const meta = A.drawer.querySelector(".meta-foot");
      const anchor = conn || meta;
      if (anchor) anchor.parentNode.insertBefore(sec, anchor);
      else A.drawer.appendChild(sec);
    }

    const openCount = items.filter(a => a.status === "open").length;
    sec.innerHTML = `
      <div class="st-sec-head">
        <span class="st-sec-title">Studio notes (${openCount} open${items.length > openCount ? `, ${items.length - openCount} resolved` : ""})</span>
        <div class="st-sec-actions">
          <button type="button" class="st-mini-btn" id="st-add-here">+ Note</button>
          <button type="button" class="st-mini-btn rec" id="st-voice-here">&#127908; Voice</button>
        </div>
      </div>
      <p class="st-hint">Tip: highlight any phrase above to pin a text or voice note directly on it.</p>
      <div id="st-drawer-comp"></div>
      <div id="st-drawer-cards"></div>
    `;

    const compSlot = sec.querySelector("#st-drawer-comp");
    const cardsSlot = sec.querySelector("#st-drawer-cards");

    sec.querySelector("#st-add-here").onclick = () => {
      activeComposer = { targetId, targetType: targetId.startsWith("L:") ? "link" : "node", quote: "", autoRecord: false };
      renderDrawerNotes();
    };
    sec.querySelector("#st-voice-here").onclick = () => {
      activeComposer = { targetId, targetType: targetId.startsWith("L:") ? "link" : "node", quote: "", autoRecord: true };
      renderDrawerNotes();
    };

    if (existingComp) {
      compSlot.appendChild(existingComp);
    } else if (activeComposer && activeComposer.targetId === targetId) {
      compSlot.appendChild(buildComposer(
        activeComposer,
        () => { activeComposer = null; renderDrawerNotes(); },
        () => { activeComposer = null; renderDrawerNotes(); }
      ));
    }

    const sorted = [...items].sort((a, b) => {
      if (a.status !== b.status) return a.status === "open" ? -1 : 1;
      return Date.parse(b.updatedAt || b.createdAt) - Date.parse(a.updatedAt || a.createdAt);
    });
    for (const ann of sorted) {
      const card = buildCard(ann);
      if (savedReplies.has(ann.id)) {
        const inp = card.querySelector(".st-reply-form textarea");
        if (inp) {
          inp.value = savedReplies.get(ann.id);
          inp.style.height = Math.min(220, Math.max(60, inp.scrollHeight)) + "px";
        }
      }
      cardsSlot.appendChild(card);
    }

    if (focusedInfo) {
      let targetEl = null;
      if (focusedInfo.kind === "composer") targetEl = focusedInfo.el;
      else if (focusedInfo.kind === "reply") {
        targetEl = cardsSlot.querySelector(`.st-card[data-ann-card="${CSS.escape(focusedInfo.annId)}"] .st-reply-form textarea`);
      }
      if (targetEl && document.contains(targetEl)) {
        targetEl.focus({ preventScroll: true });
        if (typeof focusedInfo.start === "number" && targetEl.setSelectionRange) {
          try { targetEl.setSelectionRange(focusedInfo.start, focusedInfo.end); } catch (_) {}
        }
      }
    }
  }

  // ---------------------------------------------------------------------------
  // Render Left Shared Notes Tray & Header counters
  // ---------------------------------------------------------------------------
  function renderTray(opts = {}) {
    const openCount = annotations.filter(a => a.status === "open").length;
    const cntEl = document.getElementById("st-open-cnt");
    if (cntEl) cntEl.textContent = openCount ? `· ${openCount}` : "";

    const listEl = tray.querySelector("#st-tray-list");
    const existingTrayComp = opts.preserveComposer ? listEl.querySelector(".st-composer") : null;
    const trayActive = existingTrayComp && existingTrayComp.contains(document.activeElement) ? document.activeElement : null;
    const traySel = trayActive ? [trayActive.selectionStart, trayActive.selectionEnd] : null;
    listEl.innerHTML = "";

    if (existingTrayComp) {
      listEl.appendChild(existingTrayComp);
      if (trayActive) {
        trayActive.focus({ preventScroll: true });
        if (traySel && typeof traySel[0] === "number" && trayActive.setSelectionRange) {
          try { trayActive.setSelectionRange(traySel[0], traySel[1]); } catch (_) {}
        }
      }
    } else if (activeComposer && !activeComposer.targetId) {
      listEl.appendChild(buildComposer(
        activeComposer,
        () => { activeComposer = null; renderTray(); },
        () => { activeComposer = null; renderTray(); }
      ));
    }

    const filtered = annotations.filter(a => {
      if (trayFilter === "open") return a.status === "open";
      if (trayFilter === "resolved") return a.status === "resolved";
      if (trayFilter === "mars") return a.author === "mars";
      if (trayFilter === "agent") return a.author === "agent";
      return true;
    }).sort((a, b) => Date.parse(b.updatedAt || b.createdAt) - Date.parse(a.updatedAt || a.createdAt));

    if (!filtered.length) {
      listEl.innerHTML += `<p class="st-hint" style="margin-top:0.5rem;">No notes in this view yet. Highlight any phrase in a node or click "+ General note" below.</p>`;
      return;
    }

    for (const a of filtered) {
      const item = document.createElement("div");
      item.className = `st-tray-item ${a.author === "agent" ? "st-agent" : "st-mars"} ${a.status === "resolved" ? "st-resolved" : ""}`;
      const rCount = (a.replies || []).length;
      item.innerHTML = `
        <div class="st-tray-target">${esc(targetLabel(a.targetId))}</div>
        <div style="display:flex;align-items:center;gap:0.4rem;margin-bottom:0.25rem;">
          <span class="st-author ${a.author === "agent" ? "agent" : ""}">${a.author === "agent" ? "Neon" : "Mars"}</span>
          <span class="st-time">${esc(relTime(a.updatedAt || a.createdAt))}${rCount ? ` · ${rCount} repl${rCount === 1 ? "y" : "ies"}` : ""}</span>
          ${a.audioUrl ? `<span class="st-time">· &#127908;</span>` : ""}
        </div>
        ${a.quote ? `<div class="st-quote-chip ${a.author === "agent" ? "st-agent" : ""}" style="margin-bottom:0.3rem;"><span>"${esc(a.quote)}"</span></div>` : ""}
        <div class="st-card-body">${esc(a.text || a.transcript || "(voice note)")}</div>
      `;
      item.onclick = () => jumpToTarget(a.targetId, a.quote, a.id);
      listEl.appendChild(item);
    }
  }

  function renderFocusBar() {
    const af = focusState.agent;
    const lbl = document.getElementById("st-agent-lbl");
    if (af && af.id) {
      agentChip.classList.add("on");
      const extra = af.note ? ` — ${af.note}` : (af.quote ? ` — "${af.quote.slice(0, 36)}…"` : "");
      lbl.textContent = `Neon is looking at: ${targetLabel(af.id)}${extra}`;
    } else {
      agentChip.classList.remove("on");
    }
    positionStudioOverlay();
  }

  function syncAll(opts = {}) {
    rebuildMapBadges();
    renderTray(opts);
    renderDrawerNotes(opts);
    renderFocusBar();
  }

  // Track Mars's live focus when opening/closing nodes or links
  window.addEventListener("albedo:drawer", (ev) => {
    const d = ev.detail || {};
    hideSelPop();
    renderDrawerNotes();
    api("POST", "/api/focus", {
      who: "mars",
      id: d.id || "",
      kind: d.kind || "",
    }).catch(() => {});
  });

  // ---------------------------------------------------------------------------
  // Live SSE sync from tools/studio.py
  // ---------------------------------------------------------------------------
  function setConnected(ok) {
    sseConnected = ok;
    const dot = document.getElementById("st-dot");
    if (dot) dot.classList.toggle("off", !ok);
  }

  function connectSSE() {
    const es = new EventSource("/api/events");
    es.onopen = () => setConnected(true);
    es.onerror = () => setConnected(false);

    es.addEventListener("hello", (ev) => {
      setConnected(true);
      const data = JSON.parse(ev.data);
      annotations = data.annotations || [];
      focusState = data.focus || { mars: null, agent: null };
      syncAll();
    });

    es.addEventListener("annotations", (ev) => {
      const data = JSON.parse(ev.data);
      annotations = data.annotations || [];
      syncAll({ preserveComposer: true });
    });

    es.addEventListener("focus", (ev) => {
      focusState = JSON.parse(ev.data) || { mars: null, agent: null };
      renderFocusBar();
    });

    es.addEventListener("graph", (ev) => {
      const nextGraph = JSON.parse(ev.data);
      A.applyGraphUpdate(nextGraph);
      syncAll({ preserveComposer: true });
      showToast("Map updated live");
    });
  }

  connectSSE();
})();
