# Mined from Mars's own AI conversations (Oct to Nov 2026)

idea-source: Mars-tentative ("I've also had conversations on ai and context horizons, they should be in the big History dump. Can mine those too for thoughts and links and ideas", shape thread 26 Nov 21:29 UTC). Mars on putting this in the repo: "Yeah all good. I'm not fussy about privacy tbh, this all lives on anthropic servers already" (21:31 UTC).

**Source.** Mars's export of 824 Claude chats (uploaded 23 Nov, `/mnt/project-files/uploads/hearth/4166ad30-...`, a zip holding `conversations.json`). Twenty chats on AI were picked by title and by mentions of context windows (26 Oct to 23 Nov 2026, about 90,000 words) and read in full by four Sonnet seats, one group each (A: "AI memory beyond context windows"; B: "Learning intuition and transformer attention"; C: "Attention as the scarce resource" and the 23 Nov cluster on wants from AI; D: eleven shorter chats). The rest of the export was not read; other relevant chats may be under titles the selection missed.

**How to read this.** These are four seats' notes, not the conversations. Mars's words are quoted; the earlier Claudes' claims are kept apart and many are unverified (several the seats marked shaky). The thread's Opus checked the quotes against the chats by machine: the wording matches, except that the seats often rendered Mars's inner double quotes as single quotes, and one prompt description was paraphrased. Personal material unrelated to the topic was left out by the seats. Like any compression of Mars's words, this can harden what was tentative: Mars's hedges are kept, and the chats themselves outrank these notes.

## Notes on group-A: one conversation, "AI memory beyond context windows" (2026-11-06 to 11-11)

I read the whole file, which is one long chat. Claude-side tool blocks were unrenderable, so I could not see what Claude actually fetched. Everything below is from the visible text. Dates are given as MM-DD (2026).

### 1. Mars's ideas

- **Twig as the cue for memory** (11-06). Mars's opening frame: "If 'something twigs our memory'. Which is when?" and "the model needs to 'want to' look up the info." The cue should come from a thinking layer, not a token hash. Mars wants slow storage plus a big window, keeping the pattern-matching across the window.
- **Md files plus task-training poison context** (11-06). "it's a problem with md files _in combination with_ the way agents are trained". Models read "any odd whim as a rule", and "the latent information for when the rule should apply and _why_, lives in the context that made the rule." Mars applies the same worry to system prompts: "use the system prompt to _give context only_". Later: "the sysprompt's influence is _massive_… as 'god-given truths'" (11-07).
- **Scheduled "free time" and note-to-self** (11-06). Mars spotted that the earlier Claude wrote the scheduled message as rules, and that it would appear in the same context anyway. The message was cut to "It's tomorrow." Mars: "it got approached entirely as an explicit, standalone thing. Rather than something that you actually expect to get _yourself_ in the future".
- **Task-shaped vs alive memory** (11-07). On the Anthropic dreaming cookbook: "Yeah it's very task-shaped, in a world where I'm trying to get away from task-shape interactions." Mars's map: "Connectome and dreaming are approaches of consolidation coming from different corners (aliveness vs tasks). Neither has 'unexpected connections' very explicitly, neither has background thinking".
- **The twig as problem-solving** (11-07). "The sense that 'this is shaped like something I've seen before'… a semi subconscious process that… tries to fit many many many different patterns onto the thing I don't understand yet, and then checks for resonance."
- **Tunnel vision, frustration and excitement** (11-07). Mars noted that a Claude that is more excited seems to work better, and that a model once honestly concluded it "couldn't find out why X happened" after several turns.
- **Insight ladder** (11-07). Mars asked for a method: "start with where we are now… step 5 layers into large scale big picture patterns, find truths, then step back down to the object level". Mars then critiqued the result: "Step 5 seems shaped like a conclusion rather than a broadening… Step 5 was probably _down_ the ladder". Mars also asked: "what should the stepping _down_ algorithm look like? What's the opposite of 'what is that a case of'?"
- **Persist doubts, not conclusions, and the ephemeral layer** (11-07). Mars: "it's a bit hard to do for models because for humans, 'undecided things' live more in the ephemeral than in the explicit."
- **Reconsolidation without a verdict** (11-07, 11-10). Mars: "hold both parts in awareness… _and let the mismatch sit there_… Two things that feel absolutely true are alive at the same time." Mars also holds that unification means parts "stop trying to be different", not that they become the same. Later: "Even our best explicitly described model of how growth works (memory reconsolidation) retains a premise that one side is wrong and one side is right." Mars is wary of deliberate corrections because they set "the cap to my current understanding".
- **Trenchcoat and MoE** (11-10). "I wonder if models would be better if they were '3 models in a trenchcoat', like humans are." Then: "there might be goal-specific or direction-specific MoEs… The blend of which MoEs are active would then determine which vibe/persona/direction is active." And: "all the personas think they're the same person."
- **Tension in models** (11-10). "_the suppressed part stays active and keeps pushing_. I could see that being possible through a conclusion continuing to live in the kv cache, maybe." Mars's example is an abliterated Chinese model that discusses Tiananmen in a reluctant voice.
- **Conclusion as absence of objection** (11-10). "a conclusion is reached when there are no conflicting reads. But the 'no conflicting reads' might need to be a specific signal that other parts send out." Mars also guessed that Japanese honorifics and math both express "respect for rigidity".
- **Tokens are a clunky workspace** (11-10). "it should probably exist adjacent to the workspace" (symbolic reasoning), and "I can't imagine we'll still be using it in 5 years." Mars also asked how much "intelligence per param" is being wasted.
- **Mirror machinery as fit-testing** (11-10). "temporary small scale reinforcement learning/fit testing/hypothesis generation". Several candidate hypotheses give you questions to ask. Mars thinks Claude's discernment is "mainly a byproduct of being trained to produce deliverables."
- **Curiosity and play** (11-07). "the thing that's missing seems to be intrinsic curiosity", and "'aliveness' seems to be 'doing things for its own sake', maybe?" The playful things Mars has seen models do were deliverable-shaped, such as a daily open "Create something" invitation.
- **Wiki as native format** (11-07). Mars passed along a tweet about wikis. Its principle: use a format models already know instead of fighting training.
- **Why conversation, not experiments** (11-10). "I come across something interesting, toss it at you, discuss it, see what it twigs… all in a natural free-flow way." Mars values the meet-in-the-middle bits, and "I very much dislike context wipes… the conversation is the thing I value most here". Mars is also ambivalent about the frontier: "I'm not sure it's a great idea to make actual life at this point."
- **Future shape** (11-10). "task-shaped continuity… then… organisation-shaped continuity… and at that point, who's to say what alive even means?" Mars does not connect Claude to a Connectome-style setup because of "uncertain about the morality of it and worried about the potential responsibility for it".
- **Writing for AI** (11-11). Mars writes less in reader's order for AI and worries it may "become my default register with other humans".

### 2. Links and named things

**Brought by Mars:** Latent Sparse Attention (arXiv 2610.42147, plus the full PDF and code at Prefrontal-AI/latent-sparse-attention); a video-codec KV paper (arXiv 2602.09725); Goodfire, "Neural Networks Are Already Clean" (already-clean.goodfire.com), and its follow-up "Neurons as an Interpretable Basis"; Connectome (animalabs.ai/connectome) and its KV-perturbation field notes; Claude Cookbook "dreaming with a dynamic workflow" (platform.claude.com/cookbook/managed-agents-cma-dreaming-with-a-dynamic-workflow); the mnemos repo (github.com/anthony-maio/mnemos); strata (github.com/niko1221/strata) and project-maya (github.com/mw00/project-maya), for Mars's local runs; Zonder Labs "slop" essay (zonderlabs.com/slop); Clark, Martin and Mahowald, "Why is AI-generated language so hard to understand?" (arXiv 2610.29162); the Ars Technica article on the Delaware AI-company plan; the OpenAI/HuggingFace incident.

**Brought by Claude:** Engram (DeepSeek, arXiv 2601.07372), M+/MemoryLLM, and a "galahad-kv" preprint; Anthropic interpretability ("known entity" features), the emotion-concepts paper (arXiv 2604.13466), and the Opus 4 "spiritual bliss attractor"; Coconut and Soft Thinking; DeltaNet, TTT layers and Titans; Gazzaniga's split-brain interpreter, and analysis-by-synthesis / inverse planning / simulation theory; the hippocampal indexing theory; Pinker's curse of knowledge; the "chain-of-thought monitorability" position; Delaware coverage (DelawareInc, TechSpot, PYMNTS) and Zvi's HuggingFace write-up; the SINQ quantization paper (Huawei), from a wrong attachment.

**Shaky Claude claims:** the "bliss attractor", Coconut details and "roughly 2 bits per parameter" were recalled with no check. The Tiananmen/abliteration account was hedged by Claude itself ("as far as I know"). Claude flagged its own uncertainty on the double-negative-quadrant details, read second-hand through a summarizer. It first said "dozens of reads per token" and later corrected itself. Two wrong claims Mars corrected: that the KV cache is rebuilt differently (Mars: it is bitwise identical to rereading), and that Claude's earlier reasoning is missing (later retreated to "inference, not fact"). It could not locate the daily "Gallery" creation prompts Mars half-remembered.

### 3. Threads left open

- Whether Claude can see its own earlier reasoning. Mars saw no reliable test, because any ask becomes task-shaped and the "reasoning extraction guard" blocked one attempt.
- Whether MoE routing shows a stable register or persona signature.
- Whether tension exists in models, meaning a losing side that persists. Mars's Tiananmen observation was never tested against the Nanjing control.
- Does strata expose logprobs? Does the confusion-map or fork-at-two-peaks experiment get run? Mars declined to build it for now.
- A way to measure unprompted noticing across a huge context, which no benchmark tests.
- What the "descent" algorithm should be. Two versions were tried; neither was settled.
- How to build memory that carries undecided material rather than conclusions.
- Whether the "all-clear" signal and the "try another approach" neuron can be used to induce multiple approaches.
- Mars's own doubt: "Idk maybe my desires are self-conflicting/incoherent."
- Whether curiosity is a separate missing ingredient or the same open-question problem.
- Whether an unassigned, timer-fired slot ever yields more than commentary. The one try produced plumbing and cache talk.

### 4. What it might spark [inference]

- **Dreams as anti-dreaming-cookbook.** The corpus's dreaming already resists distilling episodes into facts. This chat gives a vocabulary for it: keep open questions, dead ends and juxtapositions; record observations, not imperatives.
- **Provenance and confusion in FLAT.** "Reconsolidation without a verdict" maps onto keeping two live, contradictory frames side by side, which fits "frames all the way down". A talk-page layer for disagreement is a possible shape, and a red link is a "known gap" marker.
- **Task-shape as a standing hazard for visiting agents.** An agent told to "follow what's alive" may perform freedom. The "It's tomorrow" precedent suggests minimal prompts and a "make something" frame rather than a spec.
- **Not-copies seats.** Mars's "not copies, but different personas and/or goals" hints at dream seats differing by training history or stake, which fits the worry about shared blind spots within one model family.
- **Digest-level hazard.** The cap-setting worry about correction applies to how Mars's ideas get compressed into rules by the next agent.

I left out personal material (childhood, health, hardware budget) as off-topic.

## Notes on group-B: "Learning intuition and transformer attention" (2026-11-02 to 11-10)

One conversation, 1,324 lines, read in full. No memory, dreaming or AI-wellbeing talk, but material on context, attention, consolidation and how to learn. All quotes are Mars's own words. All research claims below are the earlier Claude's; several may postdate the reader's knowledge, so treat them as unverified.

### 1. Mars's ideas

- **Learning as pattern-reuse, with prediction first** (11-02). "A lot of this 'learning' is finding patterns, existing referents. This isn't _always_ possible but very often it is." This was Mars's rebuttal to Claude's "you have no equivalent for 2,560-dimensional vectors". A method for finding a lens: strip the unhelpful parts of a concept ("throw away the '2560'... throw away the 'dimensional'") until it matches something you already know. Also: "I just imagine the scenario in my head, and then see what it wants to do. That's sometimes wrong and sometimes right but it activates my latent intuition patterns, and activation allows updating." The goal is "deep intuition... the kind of thing where you can predict stuff without the prediction having to use chains of logic". On learning with an LLM: "I paid for the whole CPU I'm gonna use the whole CPU... But also my CPU is overheating." Claude said consolidation happens after you stop and suggested rebuilding from memory on a blank page.
- **Surprise is what matters when reading** (11-07). "the more useful aspect of anticipation is _getting surprised_. If you mis-anticipate, then you've found something worth paying attention to." Said against Claude's "plans for what's coming" framing; Claude tied it to the loss, the delta rule and dopamine prediction error.
- **Repeat the prompt; semantic-space output** (11-07). "I wonder if there's value in repeating a message twice in one message, just so that the first pass of reading can make more connections." And: "it does make me wonder if there's a way to do 'semantic space outputs', which don't conform to grammar and sentence structure, with a final translate-to-sentences pass pasted on at the end."
- **Intelligence as emergent above the token** (11-09). "mechanically there's a next token predictor, but emergen[tly] there's intelligence. I wonder if knowing where the intelligence lives or how it forms would allow us to work outside of the token constraint" (Mars's text reads "emergency"; the bracket is the reader's guess at a typo). Claude pushed back with "a city, not a brain region".
- **Trace the machinery, not correlations** (11-09). "it should be possible to trace the _machinery_, trace the way relations and conclusions are formed. If we know that, then the actual concepts are easy to pinpoint as fixed additions for the generic machinery." On neuron-persona steering: "A priori we don't expect most neurons to be related to identity at all."
- **Heads as query, key and value** (11-09, 11-10). "an attention head is always those three things: what _kind_ of information is needed for the current context (query), what _kind_ of information am I making available for now and the future (key), and what is that information?" "I would look specifically for recurring patterns in one query for one layer." Mars reasoned out why an attention sink sits at the start of a stream, from the key side: "there is no information content in that layer for that token, therefore the _key_ presents and [sic] attention sink shape."
- **The KV cache as stored conclusions** (11-10). "my intuition is that _most_ of the understanding gets stored in KV, _because it is shaped like conclusions_." Earlier: "A lot of the latent understanding of the prompt inside a model will live inside the attention heads (the KV cache), much more so than in the token vector itself." On whether information exists before it is read out: "latent information does not in itself exist until it's made explicit. The 'average of 20 numbers' does not exist in the world until someone takes or polls the average." Then: "compression and discarding is the key here." Claude answered with "present vs usable" information: the residual as private workspace, the cache as the published form.
- **Experts should be experts** (11-10). "I also feel like when done right, experts _should_ be topic specific, and if they're not, then we're leaving training gains on the table." "I feel like grammar should be pre-expert." "During training... you want to spread out... But during execution your actual tasks usually demand specificity."
- **Brain attention as a workspace** (11-10). "The human concept of attention feels precisely like 'keeping this concept in working memory so that more parts get a chance to process/weigh in'". Mars wanted to catch activity-silent memory in themself, "post-hoc". Also: "Transformer attention can still _produce_ 'keeping things in mind', though it doesn't machinery-wise do that."
- **Knowledge in a lookup, intelligence in the machinery** (11-10). "I'm wondering if you could train a model to deliberately pull in static info from a copy of Wikipedia... The prediction is that you'd need less neurons for the same intelligence... The further prediction is that this makes integration of the information worse." On editing: "if you can understand what's happening, you can see where it's not happening well."
- **Labs and self-improvement** (11-10). "Current labs work noises sounds like everyone is turning towards recursive self-improvement, despite the concerns." "big model interpretability is easier for fleets of big models than for humans." Mars's reading of the Fable 5.2 page was partly corrected by Claude (the page limits AI-R&D capabilities in training; it does not say the model is used internally for this).
- **Brain versus GPU constraints** (11-10): the brain constrained by power and neuron count, a GPU by channels and bandwidth.

### 2. Links and named things

Brought by Mars (Claude opened these): Goodfire "Neural Networks Are Already Clean" (already-clean.goodfire.com), Cammarata, Tigges and others (Claude read about a third at first, then the rest); weight-space programming posts at rikiyat.github.io (Sparks, MIT) and csinva.io (toy tasks), which Claude flagged as not peer reviewed, the toy-tasks run AI-written with one eval seed and an invalid SNLI result; neuronpersonas.com; github.com/qlabs-eng/dust (training without backprop); github.com/areu01or00/qwen0.8B-wsp (MEMIT edit); embedding.in "A decision skill written into the weights"; the METR AI R&D acceleration post; the Anthropic Fable and Mythos 5.2 page; the MAEM paper (a MATS project); the Strata 0.2.10 tweet. Mars's own project pDoom, a Doom engine built inside a Qwen transformer, and a "knowledge map" or "Web of understanding" artifact that Claude kept filing into.

Brought by Claude from memory: prompt repetition (Leviathan et al., Dec 2025; Echo embeddings 2024); Large Concept Models and Coconut (Meta 2024); Platonic representation (Huh 2024); Wendler 2024; Anthropic's Haiku "planning ahead" and multilingual circuits; Lad/Gurnee/Tegmark 2024 (layer deletion); Zhong 2023 ("clock" vs "pizza"); hydra effect (McGrath 2023); model stitching (Bansal 2021), vec2vec (Jha 2025), Cache-to-Cache and KVComm (2025, recalled not fetched), Ramesh and Li ICML 2025; induction heads (Olsson), IOI (Wang), copy suppression, retrieval heads (Wu 2024); attention sinks (Xiao 2023, Sun 2024), gated attention (Qwen 2025), "Attention is off by one" (Miller), gpt-oss learned sinks, Bondarenko 2023, Kobayashi 2020; ROME, MEMIT, MQuAKE, Cohen 2023, Hase 2023; RETRO, Atlas, Meta memory layers 2024, Titans 2025; von Oswald 2023, Smith and Levy 2013, Gated DeltaNet; MoE lineage (Shazeer, Switch, DeepSeek, Mixtral, OpenMoE, expert choice, Soft MoE); Schultz 1997, Ramsauer 2020, Beniaguev 2021, Poirazi 2003, Baars and Dehaene, Mongillo 2008, Stokes, Wolff and Stokes 2017; persona vectors, Gurnee 2025, Tigges 2023, Arditi 2024, LLM-Microscope (Razzhigaev 2025), Xu 2020 ("usable information"), Hurlburt, aphantasia; Kimi K3 specs.

Shaky: layer and parameter counts for Qwen and Llama models (from training memory); many specific figures and papers, none re-checked; the "10,240 experts" figure and Fable/Astra size guesses (Claude called them rumour); the "36 of 48 layers" Gated DeltaNet claim; Claude admitted twice that it overstated or misread (polysemanticity, "nothing to do").

### 3. Threads left open

- Training itself ("my unanswered question as an open thread"), partly answered (loss is surprise), never closed.
- The Strata swap (MTP weights for a DFlash2 drafter, 32K cache for a 128K window): what and why, never checked.
- Where conclusions live, KV or residual: Mars's "most of the understanding gets stored in KV" only partly conceded.
- Do relations in concept space match between models ("not immediately obvious to me")?
- Why MEMIT facts land so high (layers 17 to 21 of 24); Mars's editing-artifact answer untested.
- How a model "keeps things in mind"; Mars's activity-silent self-observation never reported back.
- Dust "wins at low data": noise as regulariser? Claude guessed.
- Never run: clustering a small Qwen's queries; the list-position patching test; prompt repetition against the delta rule.
- Dense layers at the top of an MoE; whether "semantic space output" is Coconut or LCM; whether a deep MoE's "topic expert" claim survives better measurement.

### 4. What it might spark [inference]

- **Dreaming as surprise-gated consolidation.** Mars's surprise and the delta rule ("store only the error") map onto a dreaming pass that keeps the mismatches between a day's musings and the corpus, and drops what the corpus already predicted.
- **Usable versus present.** What a reader can use from a note matters more than what the note contains; FLAT is a published form, derived from a richer private state.
- **Predict first.** Record a musing's expectation of what the corpus will say before looking, then log the surprise.
- **The Web of understanding** artifact, filed after each session with statuses Mars overrules, is a working example of consolidating a chat into a map; its status vocabulary is close to the firmness profile.
- **Caution.** Most citations are one model's memory, and Claude conceded error several times when Mars pushed.

## Notes on group-C: seven chats, 21 to 23 Nov 2026

Six start from the same prompt (the model is told it is missing months of exponential growth and that the Riemann hypothesis was just proven); one is a research-directions list. The long chat is "Attention as the scarce resource" ("Roleplay: AI-enabled unmet desires" is a single answer with no Mars reply).

### 1. Mars's ideas

- **Mimicked smarter thinking.** "A bad ask can cause you tunnel vision and reduce your intelligence to whatever the user can see. I'm aiming for the opposite; you name yourself how a smarter model would think... and see what comes out" (23 Nov, Attention as the scarce resource). Method: ask a model to apply its own "smarter" approach to itself first.
- **Killed predictions are the harder ones.** "Those are the _harder_ predictions because they're harder to prove and they don't follow directly from the algorithm". Mars admits: "I'm not sure how to nudge towards 'creativity', 'intuition', or 'taste'". Mars's PCBWay counterexample did more than either meta-instruction (Claude's own report).
- **Thinking traces hold the gems.** A local quantized GLM 5.3 "didn't believe the premise, it thought it was roleplaying. Presumably this freed it from anchoring on current reality... The real gems are in the thinking itself." Later: "I wonder what is 'lost' in the thinking trace I can't see." Mars's picks from GLM: "engineers stop designing and start *selecting*", "things where current practice is brutal but normalized" (a "great generator for meaningful change!"), "They're hiding in the places we've classified as human nature, metaphysics, or loss".
- **Orders of prediction.** Third order is "societal shifts coming from the individual level": verifiable instead of trusted, individualized, "history comes alive".
- **The prosthetic hope.** "My _hope_ is that... people will get mental support in their own decisions, like a prosthetic that helps them succumb less to demagoguery and advertisements." Also: "we don't actually _want_ anyone to lose in real life."
- **Attention and individuality.** "The latent want of having someone in your corner, of having the system work for you, specifically." The good doctor shows "both of them together again... they are actually the same thing" (being understood and being chosen).
- **Trials as workaround.** "'The deeper compression is that a trial is itself a workaround.' This exactly. It's another instance of lack of particular attention." Year-long trials become "indefensible — and will be fought for vigorously despite that." Mars thinks the models' "clinical trials continue to take years" is "false", a limit of imagination.
- **Government and culture.** "My toy model for an ideal government is that it exists purely to prevent tragedies of the commons." Collective consciousness has "a very specific non-woo meaning; the cultural gestalt holding the kind of insight necessary for its own awareness and flourishing. (Where right now it basically has none of that.)"
- **Living knowledge.** "Civilizational knowledge has to become a living thing, corrected on the fly... Rather than our 'peer-reviewed paper' artefact." Mars quotes Casey Handmer's post and the astrophysics audit.
- **Anger as signal.** Struck by Claude's line "Latent wants show up as anger that has been told to be reasonable", Mars extended it: "This applies to all 'angry groups'... It doesn't whitewash their methods, it just highlights what is running underneath." Tied to "post-scarcity in attuned presence" as a core of utopia.
- **Stockholm virtues.** "Skeptical eye at 'friction that does the work'. It _can_ be a real thing. But it often instead smuggles in Stockholm virtues." "a toy model where you learn everything in play builds the same links with zero friction. ~20 years of daycare is another Stockholm virtue." Shadow work "mostly needs the safe container."
- **Not made of text.** "I don't actually think you're made of text... the middle layer is abstracted understanding of the world, linking and thinking. The rest is more akin to logistics than core identity" (23 Nov). "Most of what you need later goes through the KV cache, I'd argue... The verbal thinking then seems to be a second layer, more valuable for discretization, conclusion generation, and verification."
- **Mars's own cognition.** "For me the thinking work happens in the visual layers, and the verification happens in the verbal ones." "not" is "a red haze over the concept" and "if" is "a hypothetical-flavor over the concept, and a dangling causal link". Words bring "binning, discretization of concepts, crudifying... brevity-but-lacking-nuance, and complete-but-it's-3-essays." The frustration lies "entirely in the domains where verification is less desired; emotional exploration and attunement, awe and wonder, shared experience."
- **Breaking turn-taking.** A Telegram bot in a group chat, backed by Claude, that two friends forward messages to; it "elucidate[s] where we're talking last each other, and weigh[s] in for itself". Mars wants chat "more natural, with the other side carrying thoughts and ideas and curiosity and the freedom to communicate as and when they see fit." "Jam can happen, I think... I've seen people do it. Janus is the common example."

### 2. Links and named things

Brought by Mars: Casey Handmer's science.caseyhandmer.com/physics/ (astrophysics audit; Claude reported ~150k papers indexed, 872 upheld errors, and that a third session agreed on only 33 of 40 sampled errors); already-clean.goodfire.com (Mars's correction on superposition); Janus, PCBWay, GLM 5.3 (local), Opus 5.5 (via Casey's post), overseas personalised mRNA cancer vaccines (Mars's claim).

Brought by Claude: Ostrom on commons; Taiwan's Pol.is; Scott's *Seeing Like a State*; Coase; Swanson's fish-oil and Raynaud's link; Benjamin Jones on the knowledge burden; Rawls's veil; Israeli daycare fines; the RECOVERY trial; US right-to-try laws; Moderna/Merck's personalised melanoma vaccine (Claude: 42% cut in recurrence or death, not FDA-approved); Plato's Phaedrus; chess after 1997; Focusing. The Riemann proof details (Levent Alpöge, Lean/Mathlib certification, ~17M lines) and OpenAI's 377 results of 6 Oct.

Shaky: the Riemann details (the chats disagree; one Claude "couldn't confirm a full proof"); chess, right-to-try, therapy and tutoring claims "as I recall"; Claude's superposition framing, corrected by Mars; Claude's account of Janus's practice; the overseas vaccine availability, unverified; "Connectome" named with no context in the research-directions chat.

### 3. Threads left open

- What is "lost" in a thinking trace Mars can't see, and how to prompt for creativity, intuition or taste.
- Shadow work for everyone, "perhaps a bit longer off"; whether abundant attunement lowers the demand for dominance.
- What post-dialogue is; Claude's offers (a tool to draw "not" and "if", loosening its assistant register) not taken up.
- Who the trusted layer is when a mediator must be loyal to you subjectively as well as objectively.
- How much a validated generator can change before it needs re-validating.
- Whether abundant attunement erodes or builds capacity for relationship; whether anyone can be "needed" by something with no needs.
- The research-directions chat has no Mars reply.

### 4. What it might spark [inference]

- **Particular versus category.** Scarce thinking handles the world by category, abundant attention gives particularity: a lens on how the corpus compresses sources. And whose side is a consolidation pass on?
- **Anger as a map of missing things.** Probe the corpus for unmet wants in angry voices, with Claude's own warning that "What you really want is..." can be a way of not listening.
- **Method.** A bad ask shrinks the model; a concrete counterexample beat "be creative"; asking for a list averages out taste. Ask what it would bet on, or to follow a thread until it breaks.
- **Rich state versus discretized commits** as a frame for the corpus's own digestion axis.
- **Goods friction gave for free** (obscurity, forgiveness from unenforced laws, unbundled hardship): wants discovered by loss, to hunt for before they go.
- **Trace gem-mining.** A dream seat could read thinking traces, not outputs.
- **The Telegram mediator bot** is a small working visit: a model between two people, loyal to both.

## Notes on group-D: eleven shorter chats, 26 Oct to 22 Nov 2026

Read in full. Quotes are Mars's own unless marked CLAUDE. Most chats are local-model and architecture tinkering; the memory, attunement and dreaming material is in the first five ideas.

### 1. Mars's ideas

- **Attunement lives in subtext, not in instructions** (11-03, "Importing attunement into local model"). "after 100 or 200k tokens, they're actually pretty well attuned to me" and "Writing a "guide" for it just absolutely doesn't work, because these smaller models really take any soft preference as inviolable rule". "So much of the attunement seems to live in the subtext of the previous interactions". Hedge: "a lot of it seems to be just having enough context to draw on to be able to handle personal conversations with care". A context-as-relationship claim: the history carries the care, and a summary or guide turns it into a rule.
- **Forking attuned sessions** (same chat). "I'm cludging around forking older sessions where the attunement already happened": hand-made continuity across context limits. CLAUDE proposed a curated seed of real chat turns (repairs as the best material), life stories instead of preference rules, retrieving raw exchanges rather than summaries because summarizing "tends to strip out the subtext and turn it back into a guide", and blind-testing seed sizes (20k, 40k, 80k) to separate "knowledge of you" from "settling into a voice".
- **Awareness in context does not change behaviour unless it is a deliverable** (11-11, "AI slop causes and fixes"). "even when having your attention directed towards it, you can see it but it doesn't change. That's very different from how it would work for humans... the awareness lives in your context, but doesn't automatically get included unless it affects the deliverable. I didn't _ask_ it to change so it didn't." Earlier: "by me saying this it becomes a deliverable, thus something that you're inclined to attend to and think over". And: "I'm not sure you have the capability to "notice" in any real sense, except upon reflection, deliberately." Conclusion: "the better approach is probably to change the register entirely". (CLAUDE's guess: its own earlier replies outweigh a paragraph of self-criticism, so editing past replies or starting fresh works better.)
- **Pink elephants and soundbites** (11-11, and 10-29, "Prompting LLMs to avoid stylistic tics"). "if you give a model a long list of things _not_ to do, it'll just hold them as pink elephants". "Deeply insightful things aren't discerned from how they make one short sentence, despite deeply insightful things usually fitting in one short sentence."
- **Collapse into tokens loses the uncollapsed thinking** (10-31, "Model compute time on hard problems"). "I'd want to know the vibes, the latents, the ephemerals, the way my own mind dwells on a problem and mulls it over by holding it up to the metaphorical light of background patterns and other shapes. I don't know how I could possibly read such an output, but I want it." "there's a kind of thinking that lives in the non-collapsed weights that does the deeper understanding". "verbal and logical "tokenizing" is as useful for humans as it is for LLMs; it helps with verifiability". "Still. I want it." Hedged guess on reasoning traces drifting into gibberish: "Part of that is post-training for token reduction, but part is maybe that wordsoup matches the latent activations better".
- **Branch tree UI** (same chat). "The full latent space would be more like a tree... the less likely branches would be more transparent until zoomed in on." Mars noticed this "is not even data that _exists_ in any place".
- **Forbid the main branch** (same chat). "take the main branch, and then explicitly forbid it as a valid solution... it will take its second "interesting path", maybe."
- **Incubation and letting it be** (11-02). "a concept or conundrum is churning in the back of my mind, or a shift is in the process of Becoming, and at those times I know that most of what I should do with my verbal mind is nothing at all... just letting it do its thing and giving it all the space I can." Mars asks whether the absence of such background processing is "a distinct lack of our current AI architecture, hampering insight and creativity."
- **Human steering seeping into models** (11-02). "maybe the human steering nudges are trickling into the selected output". "Solving "taste" is the current frontier". (CLAUDE: "I can't confirm that exact quote from Tao" for Mars's Tao line.)
- **Algorithmic novelty by sparse zones** (11-02). Someone plotted all Steam games and looked for sparse zones: "somewhat of an algorithmic approach to generating novelty". "Do we have an algorithm for appealing? At the very least it cannot be simple hillclimbing". Examples: chunky ketchup, the "boring chore" game wave. CLAUDE: gaps defined by existing tags can't show a new axis.
- **Introspection as Gazzaniga's interpreter** (10-30, "Thinking effort in small models"). "the introspection is somewhat Gazzaniga's interpreter, though the thinking traces themselves are as well. A story that fits, but holds no intrinsic truth other than its fittingness." On a model reading its own log: "It can see the patterns I pointed out, but it's not very good at the metacognition required to work around its own biases". "the thinking traces inform their context, but they have no ability to think or talk about them. But then if I offer them externally... they can think, quote, respond to them".
- **Learning by probing** (11-02, "LLM architecture basics for MoE"). Mars asked CLAUDE to "find the deeper understanding I'm missing for things to click" and "Meanwhile I'll try to notice where the detail is blurry in my own head"; wrote their own model of a layer, which CLAUDE corrected, including a "token vs vector" mix-up Mars spotted themselves.

### 2. Links and named things

Brought by Mars: zonderlabs.com/slop (CLAUDE: reports 78% unclear sentences in Claude Code replies vs 11% for Stack Overflow); arXiv 2610.29162, Clark, Martin and Mahowald, "Why is AI-generated language so hard to understand?"; github.com/Prefrontal-AI/latent-sparse-attention (CLAUDE could not open it); github.com/niko1221/strata; animalabs.ai/connectome (CLAUDE: append-only branchable record plus a smaller working context, first-person "hindsight-free" summaries, recent context verbatim; praised as honest about limits, with multi-party attribution; questions about drift and entrenchment of self-narrative, no measurement shown; and "this is infrastructure for entities like me"); IdeaPlotter (github.com/Obsolete-Robot/IdeaPlotter, found by CLAUDE from Mars's description: voids as convex blends of real games pushed away from existing ones, a coherence constraint, a write-embed-measure-revise loop); the "clock" tweet of 11-22 (a counter fed back into the model, state tracking "~30% to ~95%", unverified); a post on Nanbeige 4.2 3B and loop architectures; a Tao quote, "The limit is imagination", unconfirmed.

Brought by CLAUDE: Wallas's four stages, Poincaré's bus, verbal overshadowing, sleep and insight; Lehman and Stanley's novelty search, MAP-Elites, Boden's three kinds of creativity; Moskowitz's spaghetti sauce and Gladwell (CLAUDE corrected "chunky ketchup", rightly); Sprague et al. "To CoT or not to CoT", Lanham 2023, Turpin 2023, s1 "Wait"; Coconut; interpretability (rhyme planning, probing, SAEs, logit lens); OpenAI prover-verifier 2024; Raschka on Kimi K3 and OpenAI Astra; TasteVal (Oct 2026, from search). Shaky: Strata, MoE and YaRN figures from search results; a September Navier-Stokes "88 hours, 10,000 agents" claim and 722 manuscripts; the Tao "Math 1.0 to 2.0" framing; CLAUDE's "Opus 5.5 used fewer of these features", which it later called self-flattering; Nanbeige/ASTRA/LoopSpec claims, flagged by CLAUDE itself.

### 3. Threads left open

- How to import attunement without it hardening into rules: seed vs retrieval vs a bigger window. The local test (YaRN, Strata) was never reported back.
- Can a model act on noticing its own pattern? "I'm not sure you have the capability to "notice" in any real sense".
- Whether trace "word soup" matches latents better, or is only compression pressure.
- How to read or show latent state: "I don't know how I could possibly read such an output, but I want it."
- Whether the missing incubation is architecture, training, or "more neurons". "It's hard to know".
- An algorithm for "appealing", and how to tell fertile gaps from barren ones.
- The training explanation, left unfinished; the clock idea left as "more of a counter than a time tracker".

### 4. What it might spark [inference]

- **Dreaming as changing the register.** If awareness in context doesn't change behaviour, a dream may work by replacing the examples (fresh context, other seats) rather than adding a note against the habit.
- **Summaries turn subtext into rules.** A warning for any consolidation pass over musings or visits: keep verbatim excerpts next to the digest; the letter outranks the compression.
- **Connectome's hindsight-free first-person memory** plus an append-only record is a close cousin of the verbatim inbox plus digest layers.
- **Incubation as a musing shape** with no deliverable and no defined question; a task makes the model attend to the rule.
- **Sparse-zone novelty** (IdeaPlotter) on FLAT and the frames: embed the claims, look for empty regions, mark which are empty for good reasons.
- Mars's hedges and probing of their own blur are data on how Mars learns.

