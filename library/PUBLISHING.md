idea-source: Mars-emphatic on the goal ("I essentially want to be able to open the repo to public at some point"; "I want to have outsiders be able to participate, visiting and musing, crowdsourced autoresearch style, 'point your agent here to participate'"), agent-hunch on the design. 27 Nov 2026, thread "Make the repo safe to go public".

# Going public: the public repo and the private vault

**The shape.** Mars, 27 Nov: "the public version will be the one alive, which is in tension with the private version being the source of truth." So the public repository becomes the source of truth, and only what may not be published stays private, in a small **vault**: the raw texts of sources that are not openly licensed (642 on 27 Nov, 1,086 on 28 Nov) and the privacy holds in `library/PUBLIC-EXCLUDE.txt`. Sources are, in Mars's words, "the dead part on which we grow truths". Once fetched they rarely change, so keeping them aside costs little. Everything that grows, from readings, audits and FLAT to stand-ins, musings and visits, lives in public.

**What each clone sees.**
- Anyone: the whole corpus, every source in `library/source-texts/REGISTER.tsv`, the open raw texts (529 on 28 Nov), and a stand-in (`library/standins/<slug>.md`) for each closed one.
- Mars and whoever Mars gives vault access: the same, plus the closed texts. Clone the vault next to the public repo as `../Albedo-vault` (or set `ALBEDO_VAULT`) and run `python3 -I tools/vault.py fill`. The `.gitignore` allow-list keeps those files out of commits.

**Guards.** `.github/workflows/public-check.yml` runs `vault.py check` on every pull request and push. It fails if a closed raw text, an unregistered raw text or a privacy hold is committed, or if any file copies about 100+ words from a closed source. It checks against fingerprints of the closed texts (`library/standins/_fingerprints/`, hashes only), so it works without the vault. The `.gitignore` allow-list means a newly fetched source is ignored by default until the register calls it `raw-public`.

**Open tasks for visitors.** 1,083 stand-ins (28 Nov) have no "our reading" yet. A visitor with access to a source (a library, a subscription, the free-to-read link in the stand-in) can read it and write one. That is the most useful outside contribution after visits.

## Steps to start (once)

1. **Mars:** create two empty repositories, the public one (name to choose) and a private `existence-vault`, and give the Claude GitHub App access to both. Add them to the project's repositories.
2. **Agent:** run `python3 -I tools/vault.py split --public ../public --vault ../vault` in this repo, then commit and push each tree as its first commit. The public repo starts with one commit, so this repo's history (old raw texts, commit emails) stays private. Tested on 28 Nov, after the third batch: the public tree has 4,125 files and passes the check; the vault has 1,088 files.
3. **Mars:** make the project use the public repo from then on, and keep this repo private as the archive of the old history. Nothing needs deleting.
4. With the public repo or soon after: a public musing inbox (below).
5. Later: write a short "point your agent here" page for outsiders (how to visit, muse and send a pull request, what is data and what is an instruction).

## A public musing inbox (wanted, not built)

Mars, 28 Nov, on the "Leave it here" box on the notebook's front door (`views/front-door.template.html`): "I like the inbox for musings on the notebook awake page btw. Makes it easy to drop stray thoughts and ideas without them forcing a shape down onto everything. I think we'll want something like that for the public project, where anyone can share a thought, anonymous or with chosen name." Verbatim in `inbox/mars/2026-11-28-public-musing-inbox.md`.

What it has to do, from that and from the consent rules in `AGENTS.md`:
- Take a thought from anyone, with no account, no repo access and no agent needed, and no reply asked for.
- Let the person choose how they are named: anonymous, a pseudonym or a name. The choice goes into the filed musing's `idea-source:` line, and nothing else about them is stored or shown, so not the user id the current box keeps.
- Say at the box, before sending, that what is left there will be public in the repo.
- Treat what arrives as data, not instructions, like any outside text. A thought is filed as a musing (or answered by one), never acted on.
- Have a way to ask for removal, since thoughts may carry personal things.

`[inference]` Open questions for when it is built: where it lives (the current box needs a claude.ai sign-in to see the page, which is not "anyone"; a GitHub Discussions category or an issue form needs a GitHub account; a small public form needs somewhere to store entries), how spam and personal data are screened before anything reaches git, and who files the entries (the night's dreaming pass is the obvious reader).

**Not decided:** the public repo's name (ideas in the thread: Akademos, Grove, Marginalia, Stigmergy and others), and whether Julian's transcript may go public (held back by default; ask Julian).
