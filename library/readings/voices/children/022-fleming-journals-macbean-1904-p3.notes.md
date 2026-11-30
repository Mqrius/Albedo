# Notes: 022-fleming-journals-macbean-1904-p3

**Records:** 60 in the .jsonl. 41 have a child speaking in her own words (Marjorie, or a child quoted by her mother).

**Skimmed or unclear.** I read the whole chunk (about 42 KB, pages 174 to 203 of the 1904 book). I did not compare with the manuscripts or the 1934 Sidgwick edition, so spelling and word breaks follow the OCR. Many lines break across hyphens, so I avoided quotes that cross a hyphen break. The chunk has no segment ids. Refs are the printed page markers, and they sit at the foot of each page, so a ref names a page, not a line. Some markers are OCR-garbled ("i76", "i7s", "I92", "1 86"); I kept them as printed.

**Editor and frame.** MacBean's voice shapes almost every entry. Bracketed commentary and "(!)" marks are inserted into the child's text, and I recorded those as separate frame records. The sister's and mother's letters (1811) are the only adult accounts of her last days, and they are sentimental. Scott's party anecdote is told as an entertainment. The turkey and bird verses are read by the editor as moral parables.

**Schema trouble.** `agency` picks the first non-householder group, which is often the child even when an adult is the one acting. `layers.assumes` takes layer names only, so free-text preconditions had to go in `precondition`. There is no field for a frame quotation embedded inside a child's quote (record for "a fine directness this!"). The `people` list has no tag for a child who is reported by an adult but also quoted directly.

**Most surprising.** The only clear refusal in the chunk is a child's refusal to attend church, and she records it as her own sin. The strongest consent trace is a dying child asked by her mother what she wished, who names a door left open and a tune played. The adults in the frame talk about her cleverness, not about what she wanted, and the chunk contains no poor, enslaved, disabled or rural child speaking for herself.

*Correction, 28 Nov 2026 (found by the whole-book reading, `musings/2026-11-28-whole-book-fleming.md`): this chunk is mostly John Brown's essay, "Marjorie Fleming: A Story of Child-Life Fifty Years Ago", printed at the end of the 1904 book, not MacBean's narrative. Where these notes and the records credit the framing to MacBean, read Brown.*
