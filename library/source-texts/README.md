# source-texts/

Raw fetched texts, chunked for reader seats. The texts in `modern/`, `traditions/` and `ideologies/`, and the top-level chunks, are tracked in this private repo, in copyright or not. The folders marked "manifest only" or "index only" below live in the project-files copy (`/mnt/project-files/corpus/source-texts/`) and are excluded by `.gitignore`; some carry licence caveats (Bodhi, Horner and 1931-36 volumes: private research reading only, do not republish).

**Public or not.** Each work in `REGISTER.tsv` has `public_decision`: `raw-public` (its raw text is in the public repo) or `stand-in` (its raw text is in the private vault, and `corpus/standins/<slug>.md` is public instead; see `corpus/PUBLISHING.md`), with `decision_basis` saying why. Three licence signals feed it: the notice read from the text itself (`text_licence`, from `audit/LICENCES.tsv`), the publisher's deposit in Crossref (`licence_class`, from `LICENCE-LOOKUP.tsv`, built by `tools/licence_lookup.py`) and OpenAlex (`openalex_licence`, from `OPENALEX-LOOKUP.tsv`, built by `tools/openalex_licence_lookup.py`). A Creative Commons licence on the published version, or a public-domain text, makes it raw-public (NC and ND licences count, since the project is non-commercial and the texts are verbatim); anything else is a stand-in. Hand calls with reasons are `PUBLIC_OVERRIDES` in `tools/build_source_register.py`. Policy (Mars, 26-27 Nov): best effort under US and German law, in good faith, fix a specific file if a claim comes. 478 raw-public and 642 stand-ins on 27 Nov 2026.

| Folder | What | In git? |
|---|---|---|
| `001-...txt` to `012-...txt`, `INDEX-all-chunks.tsv` | first 12 non-Pali chunks (Daodejing, Analects, Gita, Marcus, Psalms, Epictetus) | yes |
| `vinaya-brahmali/` | Brahmali's English Vinaya, CC0, 65 chunks (`README.md`, `INDEX.tsv`); rebuild with `tools/bilara_to_chunks.py` from `suttacentral/bilara-data` | index only |
| `voices/<category>/` | raw fetched voice texts (women, enslaved, poor, sick, children) with `manifest.md` each (provenance, licence, mediation, gaps) | manifests only |
| `voices-chunks/` | the voice texts chunked at ~100 KB by `tools/chunk_dir.py`, with `INDEX.tsv` | index only |
| `buddhist-wider/` | Abhidhamma in English, older public-domain translations of the Sutta Piṭaka, SBE Vinaya, Jataka and verse, a 20-sutta cross-translator sample; `manifest.md` | manifest only |

**`REGISTER.tsv`** is the register of raw sources: one row per work (chunks collapsed), with DOI/ISBN, title, author, year, type, copyright and publish status, whether it is tracked in git, and whether the PDF sits on Mars's drive. Built by `corpus/tools/build_source_register.py`. Copyright, type and publish columns are heuristics, not determinations. `PDF-ON-DEVICE.txt` lists the PDFs kept outside git.

If a file you need is missing from a clone, copy it from `/mnt/project-files/corpus/source-texts/` or re-fetch it from the manifest's URL.
