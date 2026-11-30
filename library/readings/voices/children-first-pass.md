# Children and teenagers: first pass over the voice texts [view]

idea-source: Mars-emphatic (24 Nov 18:03, children and teenagers should have a voice). This is a *view*: lossy, regenerable, and one Claude's reading of one Haiku reader's records. Records are in `readings/voices/children/` (one JSONL per chunk plus a `.notes.md` twin); the chunks are in `source-texts/voices-chunks/children/`. Every quote below is copied from a record that passed `tools/check_records.py` against its chunk, with line breaks collapsed.

**Coverage, honestly.** The numbers in this first pass were taken when 23 of 31 chunks were read (1,204 records). All 31 chunks are now read (1,601 records, one Haiku reader each); the figures below have not been recomputed, so see `audit/coverage.md` for current counts. Treat everything below as leads, not results.

## Instrument check
- **Quotes held:** 0 failures in 1,204 records, 23 files. Same as the Vinaya pilot.
- **Refs were weaker than quotes, mostly through spacing.** The ref check compared raw whitespace; after the checker normalised whitespace (fixed ~18:50 UTC) the refs in 011 and 024 pass. In 012 all 60 refs are still composite (heading joined to dateline with " / "), so they are not verbatim. The quotes are verified in every file, so the pointers work.
- **Schema slips.** In 019, 027 and 028 the `layers` fields contain precondition-like words ("leisure", "food", "sleep", "money") instead of layer names; most of those 108 flagged records are from these three chunks. Count them as tag noise, not as findings.
- 202 of 1,204 records used `doesnt_fit`, so the schema is clumsier for this material than for the Vinaya.

## What the tags say (reader's tagging, not a count of the texts)
- A child or teen speaks in 588 of 1,204 records; `agency` is `speaks` in 701, `talked_about` in 314 and `acted_on` in 130.
- `consent` carries something other than `none noticed` in about half the records. Mostly it says the child *answered a question put by an adult*, which is a weaker trace than a refusal.
- Layers: records act mostly on `person` (537) and `household` (433), and *assume* `household` (584) and `institution` (449). Few reach `society` (26 acting, 62 assumed). That pattern fits the sources, which are an institution's reports and a family's journals; it does not show that children's lives are only at the household layer.

## Passages worth a person's look
- A refusal the report files as ignorance. "He was no judge o' nothin'" (1843 children's employment report, chunk 017); the reader also noted that "several Young Persons absolutely refused to make any statements whatever". Another young person: "I don't go to Sunday-school, because I don't like, and I'd rather play."
- A refusal the family pays off. "He said he could not and would not be a farmer ; so we paid him eighty dollars last fall" (Children's Aid Society letters, chunk 009).
- A child asks for the punishment and is denied it. "she never whipes me, so" (Fleming journal, chunk 020). In chunk 022 a dying girl, asked by her mother what she wishes, answers "if you would just leave the room door open a wee bit, and play The Land o' the Leal, and I will lie and think, and enjoy myself".
- Placing machinery in the child's own sentences. "Uncle said if I learn to keep my month shut, he would give me a colt" (CAS, chunk 011).
- A consent that did not help. In the 2023 Omani adolescents' study a girl says the interview "made no difference" (chunk 025). She consented to it and the researchers printed her verdict without comment.
- A voice the narrator turns into a table within a few lines: the watercress girl, "I bears the cold - you must" (Mayhew, chunk 023), whose savings club the narrator then tabulates (reader's note on chunk 024).

## What this does not show
- Almost all of the voice sits in a few sources and almost all of it passes through an adult: a commission asking questions (1843), a Society choosing which letters to print (CAS), a family choosing what to publish (Shore, Fleming), a researcher coding transcripts (Oman, East Africa). Only Fleming, Shore, Bashkirtseff and Ashford are direct young writers, and all four were literate and privileged. That is the hole, and it should be reported as a finding, not repaired.
- Haiku-alone tagging, one reader per chunk. The Vinaya pilot found that two readers on the same chunk agree on about half the people tags.

## Next
Finish 015 and the seven unread chunks; then a second reader (Sonnet) on a sample of chunks so that the children claims carry an agreement figure.
