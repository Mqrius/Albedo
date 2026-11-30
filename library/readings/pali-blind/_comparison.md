# Blind-brief vs listed-brief readers: first comparison (6 chunks, Haiku, 24 Nov 2026)

Method: the same six chunks were read once under the listed-curiosity brief (`seats/pali-reader.md`) and once under the blind brief (`seats/pali-reader-blind.md`, no curiosity list, told not to read other corpus files). Overlap was measured on refs cited in each note (script inline in `LOG.md` entry; ad hoc, not yet in tools/). One reader per cell, so this is a pilot, not a result.

| chunk | suttas cited (listed / blind / shared) | segments cited (listed / blind / shared) |
|---|---|---|
| 047-sn | 26 / 15 / 14 | 64 / 18 / 10 |
| 063-an | 26 / 23 / 18 | 40 / 28 / 7 |
| 090-kn | 35 / 18 / 14 | 64 / 28 / 4 |
| 000-dn | 1 / 1 / 1 (one long sutta) | 44 / 25 / 11 |
| 014-mn | 8 / 6 / 6 | 71 / 20 / 10 |
| 021-mn | 8 / 8 / 8 | 58 / 22 / 11 |

Reading of it [inference, one pilot]: at the level of *which suttas* the two briefs mostly agree (the listed readers cite more because the list asks for many topics). At the level of *which passages*, only about a fifth to a half of what a blind reader flags is also flagged by the listed reader. So the curiosity list does steer which passages get noticed. The blind readers' top surprises are narrative and odd (a junior monk burning grass through a keyhole to show off and then leaving town for good, `sn41.4`; Ānanda reversing his own slogans to a sick nun and stopping to explain why, `an4.159`; the nun Subhā pulling out her eye, `thig14.1`; the Buddha being cursed in the dark by a woman who saw him by lightning, `mn66`). The listed readers' top surprises are closer to the asker's themes. Neither set is "right"; the point is that the union is wider than either. Suggestion: run a blind pass over the whole canon as well, or at least a third of it, and compare. Not yet done.

Not measured: whether the blind notes' quotes are verbatim (the quote checker doesn't parse their format yet); whether blind notes contain findings the listed ones systematically miss, beyond the four examples above.

**Correction found by the KN digest seat (24 Nov):** the blind reader's gloss that the nun in `thig5.3` "ends her life" is not in the text; the verse says only that she casts the noose and "my mind was freed". A reminder that [reading] lines, even in careful-looking notes, can overreach; check the quote.

---

## Extension, 24 Nov 2026 ~16:40: 12 more blind notes (004-dn, 009-dn, 027-mn, 035-sn, 042-sn, 050-sn, 058-an, 066-an, 072-an, 079-an, 084-kn, 088-kn), 18 in total

*A crude script comparison by one Claude [inference, same caveats as above]. For each chunk I extracted `uid:segment` refs from the blind note and from the listed-brief reader note (`../pali/NNN-*.md`) with a regex, so refs written in odd forms (e.g. `iti83:2274` in 084-kn, where segment ids are unusual) are missed or mismatched: treat all numbers as floors with noise. Blind readers also added a "Deviations from my brief" section; not analysed here.*

- **Segment level:** across 18 chunks, 443 blind refs, 139 of them also cited by the listed-brief reader of the same chunk: about 31% overall, 33% as a mean per chunk (range 0% to 56%; the 0% is 084-kn, probably a ref-format artifact). The pilot's "about 20 to 45%" holds up on the larger set.
- **Sutta level:** high (42% to 100% of the smaller side's suttas shared), but in dn and mn chunks this is nearly trivial because a chunk holds only one to eight suttas. In sn and an chunks, where a chunk holds 20 to 40 suttas, sharing runs 42% to 88%.
- **Reading:** the two briefs mostly land on the same suttas and on different passages inside them. That is consistent with the listed-curiosity brief steering which segments get quoted, not which suttas get opened. It does not say which set is better. Each blind note's "most surprising" item is a different kind of thing from the listed-brief notes' items: household and bodily detail (a queen's pregnancy pleasures dn14:1.20.1; times-table drill mn107:2.9; castes of "corpse-workers and scavengers" an3.57:8.3; "decrepit old cart kept going by a rope" sn47.9:4.10-12), which the curiosity list does not ask about.
- **Not done:** reading the 12 new blind notes for items absent from all listed-brief notes (that would be the real test); any independent coding of which set found more of what Mars's letters care about.
