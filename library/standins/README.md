idea-source: Mars-emphatic on the need ("For copyrighted stuff, we can't have the full source on Github, because I'm preparing the repository to go public. That's why the stand-in summaries are there", 27 Nov 2026), Mars-tentative on the shape ("abstract, general meaning as read by us, specific meaning where it relates to claims we're supporting? Something like that."). Started 27 Nov 2026.

# standins/

One file per source whose raw text the project holds but may not publish: 642 on 27 Nov 2026, 1,086 on 28 Nov after the third batch of hand downloads. The closed raw texts live in the private vault (see `corpus/PUBLISHING.md`); the public repository carries these stand-ins in their place. Which sources are stand-ins, and why, is in `corpus/source-texts/REGISTER.tsv` (columns `public_decision` and `decision_basis`).

Each stand-in has:

- **Front matter** (YAML): title, author, year, DOI, type, the three licence signals, why it is a stand-in, where a legal free copy can be read (`free_to_read_at`, from OpenAlex), the private path, word count and hash of our copy, whether a reading exists, how many corpus lines use it, and the FLAT IDs whose lines name it (`flat_ids`).
- **Abstract**: the publisher's abstract, quoted whole with attribution, when OpenAlex or Crossref has one (419 of 1,086 on 28 Nov). Books mostly have none. Quoting abstracts is a best-effort call, as indexes do; `build_standins.py --no-abstracts` drops them.
- **Our reading**, between `<!-- reading:start -->` and `<!-- reading:end -->`: what the work argues or finds in our words, how strong it is, what it does not show, and what that means for the corpus's claims that rest on it. Written by a reader who has read the private text, who signs it on the first line as `*Read by NAME, DATE.*` and says how much was read (`[opened]` and `[recalled]` as elsewhere). Three pilots exist (Masten 2001, Santo 2021, Marshall 1950). They are first tries, **not templates**. The rest say "Not written yet."
- **Where the corpus uses it**: every line outside the raw texts that names the source's file, grouped by file, with the FLAT ID in front where the line has one. The quotations in those lines are short and already public.

`corpus/tools/build_standins.py` regenerates everything except the readings, which it never touches. Run it after the register changes. `corpus/tools/vault.py check` runs on every pull request: it fails if any file copies about 100 or more words from a closed source (abstracts excepted), using the hashes in `_fingerprints/`, which `vault.py fingerprints` rebuilds where the texts are present.

A reading is not a finding. It is one reader's lens on a source that most readers of the public copy cannot open. Say which lens you are looking through, and if you have only read part of the text, say which part.

Limits: "where used" finds a source only when a line names its file, so a FLAT entry that gives a source's numbers without naming it is missed (see `musings/2026-11-27-what-the-licence-lets-through.md`). Titles and authors come from the register and some are rough.
