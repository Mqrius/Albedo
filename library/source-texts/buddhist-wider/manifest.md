# Manifest: buddhist-wider (fetched 24 Nov 2026)

Logistics seat: raw text fetched, nothing analysed. Task from Mars via the project: fetch the Vinaya/Abhidhamma/other translations/non-Pali sources 'now the internet is open'. Out of scope by instruction (already obtained by someone else from suttacentral/bilara-data): Brahmali's Vinaya and the Pali root texts.

## How the files were obtained
- archive.org full text: `https://archive.org/download/<id>/<djvu.txt name>` (metadata via `https://archive.org/metadata/<id>`); item page `https://archive.org/details/<id>`. The text is archive.org's OCR (djvu.txt) of scans, unedited, including library stamps, margin noise, garbled Pali diacritics and page headers. Expect OCR errors; check against the scan before quoting a number or a rare word.
- SuttaCentral API `https://suttacentral.net/api/suttas/<uid>/<author_uid>?lang=en` (legacy translations; HTML stripped to text, headers added, otherwise unedited; it returned 502 often and succeeded on retry) and `https://suttacentral.net/api/suttaplex/<uid>?language=en` to learn which translators SuttaCentral hosts per sutta.
- dhammatalks.org static pages (`/suttas/<NIKAYA>/<NIKAYA><n>.html`) stripped to the `#sutta` div.
- bilara-data local clone (`translation/en/suddhaso`, `translation/en/soma`), branch published, HEAD 3c24613, segment ids retained.

## Licence and copyright, plainly
- Pre-1929 items: public domain in the US; they are old enough to be public domain in the UK too except where a translator died after 1955 (check before any republication). The legacy SuttaCentral texts of **Bhikkhu Bodhi and I. B. Horner (and Nanamoli, Kelly-Sawyer-Yareham, Suddhaso legacy, Thanissaro via Access to Insight)** are hosted by SuttaCentral but the copyright belongs to the translators or publishers (Wisdom Publications, PTS, BPS, etc.). They are here **for private research reading only; do not republish, quote at length or redistribute.**
- Items marked UNVERIFIED (1931-36 PTS and HOS volumes: Gradual Sayings, Path of Purity pts 2-3, Chalmers Sutta-Nipata) may still be in copyright, depending on renewal and the translators' death dates. Same rule: private research reading only. Archive.org items from the Digital Library of India (`in.ernet.dli.*`, `in.gov.ignca.*`, `dli.*`) are scanned library copies, not a licence.
- dhammatalks.org states on its home page that all its content is meant to be released under Creative Commons Attribution-NonCommercial 4.0 (older works 'for free distribution only'). Bilara-data: CC0 for Soma and Suddhaso (per `_publication.json`).
- Rhys Davids and others' scans: the Sacred Books of the East text itself is PD; the archive.org `mlbd.*` items are 2000s-era reprint scans (the text is still the 1880s text).

## Not fetched
- Horner's The Middle Length Sayings (archive.org `middlelengthsayi000{1,2,3}ibho`) is a lending-library item (access-restricted, djvu.txt returns 302 to login): valuable for MN 142 and 144 (Horner not on SuttaCentral for those) but not fetched; I did not try to bypass the lending restriction.
- Bodhi's Middle Length Discourses, Connected Discourses, Numerical Discourses (Wisdom) in full: copyrighted, not on any open host; only the Bodhi texts SuttaCentral lists are in cross-translator/.
- Walshe's Long Discourses, Nanamoli's Path of Purification (archive.org `Visuddhimagga-ThePathOfPurification`, 20,000 downloads, is in copyright 1956/1991 BPS): valuable, not fetched, in copyright.
- Mrs Rhys Davids' The Minor Anthologies I (Dhammapada, Khuddakapatha, 1931) and Woodward's Minor Anthologies II (Udana, Itivuttaka, 1935/48): possibly still in copyright; not fetched.
- Jataka vol. VII (index) and the Jataka verse-by-verse Pali are not fetched. Archive.org has `complete-cowell-jataka-six-volumes-in-one` as a single-file alternative.
- Kindred Sayings: Part II duplicate and the Dialogues vol. 1 second scan were deleted as duplicates.

## Source files

Sizes in KB are the saved file sizes. Every file listed was saved complete (OCR of the whole archive.org item) unless noted.

### abhidhamma-en/dhammasangani-rhys-davids-1900-psychological-ethics.txt
- title/author: A Buddhist Manual of Psychological Ethics of the Fourth Century B.C. (Dhammasangani), tr. Caroline A. F. Rhys Davids
- date and place: 1900, London (PTS/Royal Asiatic Society)
- URL fetched: https://archive.org/details/buddhistmanualof00davirich (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Single translator, with a long introduction and her own explanatory notes using Buddhaghosa's commentary; Rhys Davids' technical English renderings (e.g. 'psychological' vocabulary) are her own and heavily interpretive. [recalled]
- size: 924 KB; complete: yes. Reader should know: Whole book incl. her 'Introductory essay' (c. 100 pp) and footnotes. OCR of a scan; Pali words are garbled.

### abhidhamma-en/kathavatthu-aung-rhys-davids-1915-points-of-controversy.txt
- title/author: Points of Controversy, or Subjects of Discourse (Kathavatthu), tr. Shwe Zan Aung and Mrs Rhys Davids
- date and place: 1915, London (PTS)
- URL fetched: https://archive.org/details/pointsofcontrove00mogg (djvu.txt via /download/)
- licence/status: Pre-1929 US PD (archive.org metadata silent)
- mediation: Aung supplied the Burmese-Theravada literal rendering from the commentary; Mrs Rhys Davids edited into English and wrote the introduction and notes (some footnotes polemic about 'original Buddhism'). [recalled]
- size: 1009 KB; complete: yes. Reader should know: Complete incl. appendices and Commentary-derived notes.

### abhidhamma-en/visuddhimagga-pe-maung-tin-path-of-purity-pt1-1922.txt
- title/author: The Path of Purity, Part I (Visuddhimagga, Sila and Dhutanga and part of Samadhi), tr. Pe Maung Tin
- date and place: 1922, London (PTS Translation Series 11)
- URL fetched: https://archive.org/details/pathofpuritybein01budduoft (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Burmese translator working under PTS editing (Mrs Rhys Davids); the file begins with a Shastri Indo-Canadian Institute library stamp page.
- size: 234 KB; complete: yes. Reader should know: Part I only in this file (precedes pt2, pt3).

### abhidhamma-en/visuddhimagga-pe-maung-tin-path-of-purity-pt2-1929-31.txt
- title/author: The Path of Purity, Part II, tr. Pe Maung Tin
- date and place: 1929 (scan catalogued 1931), London (PTS)
- URL fetched: https://archive.org/details/in.gov.ignca.9221 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: As above; scan from the Archaeological Survey of India library (Digital Library of India).
- size: 890 KB; complete: yes. Reader should know: Part II, Samadhi continued.

### abhidhamma-en/visuddhimagga-pe-maung-tin-path-of-purity-pt3-1931.txt
- title/author: The Path of Purity, Part III, tr. Pe Maung Tin
- date and place: 1931, London (PTS)
- URL fetched: https://archive.org/details/in.gov.ignca.9223 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: As above.
- size: 876 KB; complete: yes. Reader should know: Part III (understanding/panna, per the canonical order of the work). Pts 1-3 together are Tin's whole translation [recalled].

### abhidhamma-en/atthasalini-expositor-pe-maung-tin-vol1-1920.txt
- title/author: The Expositor (Atthasalini), Buddhaghosa's commentary on the Dhammasangani, vol. I, tr. Maung Tin, ed. Mrs Rhys Davids
- date and place: 1920, London (PTS Translation Series 8)
- URL fetched: https://archive.org/details/india.history.resource.118392 (djvu.txt via /download/)
- licence/status: Pre-1929 US PD (item metadata silent)
- mediation: Burmese translator, English edited and footnoted by Mrs Rhys Davids; commentarial (5th c. Sinhalese-Pali tradition) not canonical.
- size: 642 KB; complete: yes. Reader should know: Vol I of two.

### abhidhamma-en/atthasalini-expositor-pe-maung-tin-vol2-1921.txt
- title/author: The Expositor (Atthasalini), vol. II
- date and place: 1921, London (PTS Translation Series 9)
- URL fetched: https://archive.org/details/india.history.resource.117498 (djvu.txt via /download/)
- licence/status: Pre-1929 US PD
- mediation: as vol I
- size: 576 KB; complete: yes. Reader should know: Vol II of two.

### abhidhamma-en/abhidhammattha-sangaha-compendium-of-philosophy-aung-1910.txt
- title/author: Compendium of Philosophy (Abhidhammattha-sangaha of Anuruddha), tr. Shwe Zan Aung, rev. and ed. Mrs Rhys Davids
- date and place: 1910, London (PTS Translation Series 2)
- URL fetched: https://archive.org/details/compendiumofphil00anurrich (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Burmese lay scholar's translation, extensively revised by Mrs Rhys Davids; includes Aung's Introduction and the long Appendices (tables, diagrams flattened in OCR).
- size: 725 KB; complete: yes. Reader should know: Whole book; tables are mangled by OCR.

### abhidhamma-en/puggalapannatti-designation-of-human-types-law-1924.txt
- title/author: A Designation of Human Types (Puggala-paññatti), tr. B. C. Law
- date and place: 1924, London (PTS Translation Series 12)
- URL fetched: https://archive.org/details/designationofhum00unse (djvu.txt via /download/)
- licence/status: US PD (pub. 1924); item metadata silent
- mediation: Indian scholar (B.C. Law) translator; short and literal; editing by PTS.
- size: 215 KB; complete: yes. Reader should know: Whole book.

### abhidhamma-en/yogavacara-manual-of-a-mystic-woodward-1916.txt
- title/author: Manual of a Mystic (Yogavachara's manual; Pali-Sinhalese), tr. F. L. Woodward, ed. Mrs Rhys Davids
- date and place: 1916, London (PTS Translation Series 6)
- URL fetched: https://archive.org/details/manualofmysticbe00wood (djvu.txt via /download/)
- licence/status: US PD
- mediation: Late Sinhalese meditation manual, not Abhidhamma proper; included as 'other commentarial/meditation English'.
- size: 351 KB; complete: yes. Reader should know: Whole book.

### abhidhamma-en/dhammapada-commentary-buddhist-legends-burlingame-1921-pt1.txt
- title/author: Buddhist Legends (translation of Dhammapadatthakatha, Books 1-?), tr. Eugene Watson Burlingame, Harvard Oriental Series 28
- date and place: 1921, Cambridge MA (Harvard UP)
- URL fetched: https://archive.org/details/buddhistlegends01budd (djvu.txt via /download/)
- licence/status: US PD (1921)
- mediation: American Sanskritist's translation of the Dhammapada commentary stories; narrative frame of each verse; commentarial voice. Many stories feature women, children, slaves and the poor as characters.
- size: 1121 KB; complete: yes. Reader should know: Part 1 of 3 (HOS 28).

### abhidhamma-en/dhammapada-commentary-buddhist-legends-burlingame-1921-pt2.txt
- title/author: Buddhist Legends, pt 2 (HOS 29)
- date and place: 1921, Cambridge MA
- URL fetched: https://archive.org/details/buddhistlegends02budd (djvu.txt via /download/)
- licence/status: US PD (1921)
- mediation: as pt1
- size: 1050 KB; complete: yes. Reader should know: Part 2 of 3.

### abhidhamma-en/dhammapada-commentary-buddhist-legends-burlingame-1921-pt3.txt
- title/author: Buddhist Legends, pt 3 (HOS 30)
- date and place: 1921, Cambridge MA
- URL fetched: https://archive.org/details/buddhistlegends03budd (djvu.txt via /download/)
- licence/status: US PD (1921)
- mediation: as pt1
- size: 1148 KB; complete: yes. Reader should know: Part 3 of 3.

### sutta-older-en/dn-dialogues-of-the-buddha-rhys-davids-vol1-1899.txt
- title/author: Dialogues of the Buddha, Part I (DN 1-13), tr. T. W. Rhys Davids, Sacred Books of the Buddhists II
- date and place: 1899, London (Henry Frowde)
- URL fetched: https://archive.org/details/dialoguesofbuddh01davi (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Single Orientalist translator; Victorian vocabulary; long introductions and footnotes with comparative-religion apparatus; occasional Latin in place of Pali for 'indelicate' passages [recalled].
- size: 849 KB; complete: yes. Reader should know: Vol 1: first DN suttas (Brahmajala onward). (An extra scan of the same volume, dialoguesofbuddh00davi, was fetched and discarded as duplicate.)

### sutta-older-en/dn-dialogues-of-the-buddha-rhys-davids-vol2-1910.txt
- title/author: Dialogues of the Buddha, Part II (DN 14-23), tr. T. W. and C. A. F. Rhys Davids
- date and place: 1910, London (Frowde)
- URL fetched: https://archive.org/details/dialoguesofbuddh02davi (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Rhys Davids with Mrs Rhys Davids translating the Mahapadana-to-Payasi cluster; DN 21 (Sakka's Questions) is here.
- size: 893 KB; complete: yes. Reader should know: DN 21 is in this volume [recalled]. Compare dn21 in cross-translator/.

### sutta-older-en/dn-dialogues-of-the-buddha-rhys-davids-vol3-1921.txt
- title/author: Dialogues of the Buddha, Part III (DN 24-34), tr. T. W. and C. A. F. Rhys Davids
- date and place: 1921, London (Frowde)
- URL fetched: https://archive.org/details/dialoguesofbuddh03davi (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Translated by T. W. with Mrs Rhys Davids; DN 31 Sigalovada appears in the contents as 'The Sigala Homily'.
- size: 630 KB; complete: yes. Reader should know: DN 24-34.

### sutta-older-en/mn-further-dialogues-chalmers-vol1-1926.txt
- title/author: Further Dialogues of the Buddha, vol. I (first half of MN), tr. Lord Chalmers, Sacred Books of the Buddhists V
- date and place: 1926, London (Frowde)
- URL fetched: https://archive.org/details/in.gov.ignca.9135 (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: Colonial administrator (Governor of Ceylon) and Pali scholar, deliberately plain English; scan from Archaeological Survey of India library.
- size: 1636 KB; complete: yes. Reader should know: Vol 1 (MN 21 Kakacupama is in it, confirmed by grep). 1.6 MB of OCR: expect long stretches of noise.

### sutta-older-en/mn-further-dialogues-chalmers-vol2-1927.txt
- title/author: Further Dialogues of the Buddha, vol. II (rest of MN), tr. Lord Chalmers
- date and place: 1927, London (Frowde)
- URL fetched: https://archive.org/details/in.gov.ignca.9219 (djvu.txt via /download/)
- licence/status: US public domain (published <=1930); archive.org flags NOT_IN_COPYRIGHT where noted in item metadata
- mediation: as vol I; later MN suttas (MN 142 and 144 expected here [recalled, not grepped]).
- size: 807 KB; complete: yes. Reader should know: Vol 2.

### sutta-older-en/sn-kindred-sayings-rhys-davids-part1-1917.txt
- title/author: The Book of the Kindred Sayings (Samyutta-Nikaya) Part I (Sagatha-vagga), tr. Mrs Rhys Davids, PTS TS 7
- date and place: 1917, London (PTS)
- URL fetched: https://archive.org/details/in.gov.ignca.9211 (djvu.txt via /download/)
- licence/status: US PD (1917)
- mediation: Mrs Rhys Davids' English in a deliberately archaising 'sacred book' register; SN 3.8 (Mallika) appears (grep).
- size: 585 KB; complete: yes. Reader should know: Part I.

### sutta-older-en/sn-kindred-sayings-woodward-part2-1922.txt
- title/author: Kindred Sayings Part II (Nidana-vagga), tr. F. L. Woodward, ed. Mrs Rhys Davids, PTS TS 10
- date and place: 1922, London
- URL fetched: https://archive.org/details/thebookofthekindredsayingspartiimrsrhysdavids_202003_398_D (djvu.txt via /download/)
- licence/status: US PD; item metadata marks cc0 (uploader's dedication, not authoritative)
- mediation: Woodward (schoolmaster, Ceylon/Sri Lanka) translation edited by Mrs Rhys Davids.
- size: 653 KB; complete: yes. Reader should know: Part II. A second identical upload (…part2samyuttanikaya…_84_j) was verified byte-identical and discarded.

### sutta-older-en/sn-kindred-sayings-woodward-part3-1925.txt
- title/author: Kindred Sayings Part III (Khandha-vagga), tr. F. L. Woodward, PTS TS 13
- date and place: 1925 (scan catalogued 1930), London
- URL fetched: https://archive.org/details/in.ernet.dli.2015.188920 (djvu.txt via /download/)
- licence/status: US PD (1925)
- mediation: Woodward; SN 22.87 (Vakkali) confirmed by grep.
- size: 435 KB; complete: yes. Reader should know: Part III.

### sutta-older-en/sn-kindred-sayings-woodward-part4-1927.txt
- title/author: Kindred Sayings Part IV (Salayatana-vagga), tr. F. L. Woodward, PTS TS 14
- date and place: 1927, London
- URL fetched: https://archive.org/details/in.gov.ignca.9218 (djvu.txt via /download/)
- licence/status: US PD (1927)
- mediation: Woodward; SN 35.87 (Channa) and SN 42.11 (Bhadraka) expected here [recalled].
- size: 577 KB; complete: yes. Reader should know: Part IV.

### sutta-older-en/sn-kindred-sayings-woodward-part5-1930.txt
- title/author: Kindred Sayings Part V (Maha-vagga), tr. F. L. Woodward, PTS TS 16
- date and place: 1930, London
- URL fetched: https://archive.org/details/in.ernet.dli.2015.283033 (djvu.txt via /download/)
- licence/status: US PD (pub. 1930; entered PD 1 Jan 2026) [recalled calculation]
- mediation: Woodward; SN 51.13 and SN 54.9 (Vesali) expected here [recalled].
- size: 803 KB; complete: yes. Reader should know: Part V.

### sutta-older-en/an-gradual-sayings-woodward-vol1-1932.txt
- title/author: The Book of the Gradual Sayings, vol. I (Ones, Twos, Threes), tr. F. L. Woodward, PTS TS 22
- date and place: 1932, London
- URL fetched: https://archive.org/details/in.ernet.dli.2015.14819 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: Woodward; AN 3.68 (sectarian grounds) confirmed by grep; 3.70 (Uposatha) expected.
- size: 577 KB; complete: yes. Reader should know: Vol I.

### sutta-older-en/an-gradual-sayings-woodward-vol2-1933.txt
- title/author: Gradual Sayings, vol. II (Fours), tr. F. L. Woodward, PTS TS 24
- date and place: 1933, London
- URL fetched: https://archive.org/details/dli.ernet.20678 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: Woodward.
- size: 561 KB; complete: yes. Reader should know: Vol II.

### sutta-older-en/an-gradual-sayings-woodward-vol3-1934.txt
- title/author: Gradual Sayings, vol. III (Fives and Sixes), tr. F. L. Woodward, PTS TS 25
- date and place: 1934, London
- URL fetched: https://archive.org/details/in.ernet.dli.2015.283031 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: Woodward; AN 5.151 (Saddhamma chapter) confirmed by grep; 5.161 expected.
- size: 691 KB; complete: yes. Reader should know: Vol III.

### sutta-older-en/an-gradual-sayings-hare-vol4-1935.txt
- title/author: Gradual Sayings, vol. IV (Sevens, Eights, Nines), tr. E. M. Hare, PTS TS 26
- date and place: 1935, London
- URL fetched: https://archive.org/details/in.ernet.dli.2015.283032 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: E. M. Hare (not Woodward); AN 8.41 expected here (Uposatha chapter present).
- size: 671 KB; complete: yes. Reader should know: Vol IV.

### sutta-older-en/an-gradual-sayings-woodward-vol5-1936.txt
- title/author: Gradual Sayings, vol. V (Tens and Elevens), tr. F. L. Woodward, PTS TS 27
- date and place: 1936, London
- URL fetched: https://archive.org/details/india.history.resource.112132 (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: Woodward.
- size: 497 KB; complete: yes. Reader should know: Vol V.

### sutta-older-en/sbe10-dhammapada-muller-and-sutta-nipata-fausboll-1881.txt
- title/author: Sacred Books of the East vol. 10: The Dhammapada (tr. F. Max Muller) and The Sutta-Nipata (tr. V. Fausboll)
- date and place: 1881, Oxford (Clarendon)
- URL fetched: https://archive.org/details/mlbd.dhammapadasuttni0000fmax (djvu.txt via /download/)
- licence/status: PD (1881). Note: archive.org item id prefix 'mlbd' suggests a Motilal Banarsidass reprint scan [recalled]; text is the 1881 SBE
- mediation: Muller (Sanskritist, no Buddhist training) for the Dhammapada; Fausboll (Danish) for Sutta-Nipata, in a Victorian 'sacred book' register.
- size: 626 KB; complete: yes. Reader should know: Whole volume (note: this volume uses Fausboll's text, not the PTS numbering of verses).

### sutta-older-en/sbe11-buddhist-suttas-rhys-davids-1881.txt
- title/author: Sacred Books of the East vol. 11: Buddhist Suttas (Maha-parinibbana, Dhammakakkappavattana, Tevigga, Akankheyya, Ketokhila, Maha-sudassana, Sabbasava), tr. T. W. Rhys Davids
- date and place: 1881, Oxford
- URL fetched: https://archive.org/details/buddhistsuttas00daviuoft (djvu.txt via /download/)
- licence/status: PD (archive.org NOT_IN_COPYRIGHT)
- mediation: Rhys Davids' early translation, later superseded by his own Dialogues (for DN).
- size: 756 KB; complete: yes. Reader should know: Whole volume.

### sutta-older-en/snp-sutta-nipata-chalmers-buddhas-teachings-1932.txt
- title/author: Buddha's Teachings, being the Sutta-Nipata or Discourse-Collection, tr. Lord Chalmers, Harvard Oriental Series 37
- date and place: 1932, Cambridge MA
- URL fetched: https://archive.org/details/buddhasteachings032310mbp (djvu.txt via /download/)
- licence/status: UNVERIFIED: published 1931-36 (or later reissue scan); possibly still in copyright in the US and, for some translators, in the UK. Fetched for private research reading only; do not republish
- mediation: Chalmers (see MN); verse/prose Sutta-Nipata, plain English.
- size: 533 KB; complete: yes. Reader should know: Complete Sutta-Nipata (a verse-rich text with many first-person utterances, e.g. Dhaniya, Sela).

### vinaya-sbe-en/sbe13-vinaya-texts-pt1-rhys-davids-oldenberg-1881.txt
- title/author: Vinaya Texts Part I (Patimokkha; Mahavagga I-IV), tr. T. W. Rhys Davids and H. Oldenberg, SBE 13
- date and place: 1881, Oxford
- URL fetched: https://archive.org/details/mlbd.vinayatextstrans0000thom_q8c1 (djvu.txt via /download/)
- licence/status: PD (1881)
- mediation: Victorian translation of the Pali Vinaya for cross-checking Brahmali; the Pali Vinaya text edited by Oldenberg (German), translation by both. Prudish/Latinised treatment of sexual rules [recalled].
- size: 633 KB; complete: yes. Reader should know: Part 1. Compare Brahmali (already obtained elsewhere).

### vinaya-sbe-en/sbe17-vinaya-texts-pt2-rhys-davids-oldenberg-1882.txt
- title/author: Vinaya Texts Part II (Mahavagga V-X; Cullavagga I-III), SBE 17
- date and place: 1882, Oxford
- URL fetched: https://archive.org/details/mlbd.vinayatextsparti0000thom_i1k9 (djvu.txt via /download/)
- licence/status: PD (1882)
- mediation: as above
- size: 697 KB; complete: yes. Reader should know: Part 2.

### vinaya-sbe-en/sbe20-vinaya-texts-pt3-rhys-davids-oldenberg-1885.txt
- title/author: Vinaya Texts Part III (Cullavagga IV-XII), SBE 20
- date and place: 1885, Oxford
- URL fetched: https://archive.org/details/mlbd.vinayatextsparti0001thom (djvu.txt via /download/)
- licence/status: PD (1885)
- mediation: as above; includes bhikkhuni-khandhaka (Cullavagga X) and the council narratives.
- size: 737 KB; complete: yes. Reader should know: Part 3.

### jataka-verse-misc-en/jataka-cowell-vol1-1895.txt
- title/author: The Jataka, or Stories of the Buddha's former births, vol. I (Nos 1-150), tr. under E. B. Cowell, tr. R. Chalmers
- date and place: 1895, Cambridge UP
- URL fetched: https://archive.org/details/jatakaorstorieso01cowe (djvu.txt via /download/)
- licence/status: PD (1895)
- mediation: Cambridge team translation of the (mainly prose commentary) Jatakatthavannana; each volume by a different translator (vol I Chalmers).
- size: 1070 KB; complete: yes. Reader should know: Vol I.

### jataka-verse-misc-en/jataka-cowell-vol2-1895.txt
- title/author: Jataka vol. II (Nos 151-300), tr. W. H. D. Rouse
- date and place: 1895, Cambridge UP
- URL fetched: https://archive.org/details/jatakaorstorieso02cowe (djvu.txt via /download/)
- licence/status: PD (1895)
- mediation: as vol I
- size: 906 KB; complete: yes. Reader should know: Vol II.

### jataka-verse-misc-en/jataka-cowell-vol3-1897.txt
- title/author: Jataka vol. III (Nos 301-400), tr. Robert Chalmers
- date and place: 1897, Cambridge UP
- URL fetched: https://archive.org/details/jatakaorstoriesofb03cowe (djvu.txt via /download/)
- licence/status: PD (1897)
- mediation: as vol I
- size: 938 KB; complete: yes. Reader should know: Vol III.

### jataka-verse-misc-en/jataka-rouse-vol4-1901.txt
- title/author: Jataka vol. IV (Nos 401-ca 477), tr. W. H. D. Rouse
- date and place: 1901, Cambridge UP
- URL fetched: https://archive.org/details/dli.ernet.18111 (djvu.txt via /download/)
- licence/status: PD (1901)
- mediation: as vol I; Digital Library of India scan, edited Cowell series
- size: 876 KB; complete: yes. Reader should know: Vol IV.

### jataka-verse-misc-en/jataka-francis-vol5-1905.txt
- title/author: Jataka vol. V (Nos 478-?), tr. H. T. Francis and R. A. Neil
- date and place: 1905, Cambridge UP
- URL fetched: https://archive.org/details/in.ernet.dli.2015.283271 (djvu.txt via /download/)
- licence/status: PD (1905)
- mediation: as vol I (Francis & Neil)
- size: 1935 KB; complete: yes. Reader should know: Vol V (1.9 MB: includes large OCR noise).

### jataka-verse-misc-en/jataka-cowell-vol6-1907.txt
- title/author: Jataka vol. VI (Nos 538-547 incl. Vessantara), tr. E. B. Cowell and W. H. D. Rouse; with index volume contents
- date and place: 1907, Cambridge UP
- URL fetched: https://archive.org/details/jatakaorstorieso06cowe (djvu.txt via /download/)
- licence/status: PD (1907)
- mediation: as vol I
- size: 1052 KB; complete: yes. Reader should know: Vol VI. Vol VII (index) not fetched.

### jataka-verse-misc-en/therigatha-psalms-of-the-sisters-mrs-rhys-davids-1909.txt
- title/author: Psalms of the Early Buddhists I: Psalms of the Sisters (Therigatha), tr. Mrs C. A. F. Rhys Davids, PTS TS 1
- date and place: 1909, London (PTS)
- URL fetched: https://archive.org/details/psalmsofearlybud01davi (djvu.txt via /download/)
- licence/status: US PD (1909)
- mediation: Mrs Rhys Davids' Biblical-psalm style English with her own long Introduction and biographical notes from Dhammapala's commentary; THIS file covers thig1.1 and all women's poems.
- size: 434 KB; complete: yes. Reader should know: Whole book: women speak in the first person, mediated through her Victorian 'Psalms' register.

### jataka-verse-misc-en/theragatha-psalms-of-the-brethren-mrs-rhys-davids-1913.txt
- title/author: Psalms of the Early Buddhists II: Psalms of the Brethren (Theragatha), tr. Mrs C. A. F. Rhys Davids, PTS TS 4
- date and place: 1913, London (PTS)
- URL fetched: https://archive.org/details/psalmsofearlybud02davi (djvu.txt via /download/)
- licence/status: US PD (1913)
- mediation: as 1909
- size: 969 KB; complete: yes. Reader should know: Whole book.

### jataka-verse-misc-en/dhammapada-hymns-of-the-faith-edmunds-1902.txt
- title/author: Hymns of the Faith (Dhammapada), tr. Albert J. Edmunds
- date and place: 1902, Chicago (Open Court)
- URL fetched: https://archive.org/details/hymnsfaith00edmu (djvu.txt via /download/)
- licence/status: PD (1902)
- mediation: American Quaker/Theosophical translator; includes Chinese-parallel verses; non-academic.
- size: 133 KB; complete: yes. Reader should know: Whole book.

### jataka-verse-misc-en/warren-buddhism-in-translations-1896.txt
- title/author: Buddhism in Translations: passages selected from the Buddhist sacred books, tr. Henry Clarke Warren, HOS 3
- date and place: 1896, Cambridge MA
- URL fetched: https://archive.org/details/buddhismintransl00warruoft (djvu.txt via /download/)
- licence/status: PD (1896)
- mediation: American translator's anthology (Pali, Visuddhimagga-heavy) with extracts of many suttas.
- size: 1244 KB; complete: yes. Reader should know: Whole book; 1.2 MB.

### jataka-verse-misc-en/sbe35-milinda-pt1-rhys-davids-1890.txt
- title/author: The Questions of King Milinda Part I, SBE 35
- date and place: 1890, Oxford
- URL fetched: https://archive.org/details/mlbd.questionsofkingm0000vol-35.thom_w1l5 (djvu.txt via /download/)
- licence/status: PD (1890)
- mediation: Rhys Davids; the Milindapanha (Pali, non-canonical in Theravada Sri Lanka, canonical in Burma).
- size: 616 KB; complete: yes. Reader should know: Part 1 (Bks I-III).

### jataka-verse-misc-en/sbe36-milinda-pt2-rhys-davids-1894.txt
- title/author: The Questions of King Milinda Part II, SBE 36
- date and place: 1894, Oxford
- URL fetched: https://archive.org/details/mlbd.sacredbooksofeas0000vol-36.fmax (djvu.txt via /download/)
- licence/status: PD (1894)
- mediation: as above; note Rhys Davids omitted Book IV dilemmas 6 and 21 (see archive.org rhys-davids-milinda-two-dilemmas-tilford, not fetched).
- size: 689 KB; complete: yes. Reader should know: Part 2 (Bks IV-VII).

### jataka-verse-misc-en/sbe49-buddhist-mahayana-texts-cowell-muller-takakusu-1894.txt
- title/author: SBE 49: Buddhist Mahayana Texts (Buddhacarita, Larger and Smaller Sukhavati-vyuha, Vajracchedika, Prajnaparamita-hridaya, Amitayur-dhyana sutra), tr. E. B. Cowell, F. Max Muller, J. Takakusu
- date and place: 1894, Oxford
- URL fetched: https://archive.org/details/in.ernet.dli.2015.226564 (djvu.txt via /download/)
- licence/status: PD (1894)
- mediation: Sanskrit and Chinese-via-Japanese sources translated by Victorian philologists; non-Pali.
- size: 693 KB; complete: yes. Reader should know: Complete; Digital Library of India scan.

Subtotal long-form files: 36163 KB (35.3 MB)

## cross-translator/ (part 3): 20-sutta sample

One file per sutta per translator, named `<uid>__<translator>.txt`. Sujato's own English is not copied (the project has it). Header lines (starting `#`) say the source URL. The cross-translator folder has 32 files covering 17 of the 20 uids.

| uid | files | not found |
|---|---|---|
| an5.161 | thanissaro-dhammatalks, thanissaro-ati | Bodhi (not on SC; Wisdom copyright) |
| an5.151 | thanissaro-dhammatalks | none other on SC |
| mn21 | horner, nanamoli (Nanamoli 1977 via SC), thanissaro-dhammatalks | Bodhi not listed on SC for mn21 |
| mn20 | bodhi, horner, suddhaso (bilara-data), thanissaro-dhammatalks | SC also lists a second suddhaso 2016 text (API returned no text) |
| mn4 | bodhi, horner, suddhaso-sc-legacy, thanissaro-dhammatalks | |
| mn87 | horner, suddhaso-sc-legacy, thanissaro-dhammatalks | Bodhi not listed |
| mn142 | NOTHING | SC lists only Sujato; Thanissaro has no dhammatalks page (404); Horner is in the lending-only archive.org copy; Chalmers vol 2 and Pe Maung Tin-era texts in sutta-older-en/ cover it |
| mn144 | NOTHING | SC lists only Sujato; dhammatalks 404; see mn144 parallel SN 35.87 (Bodhi file there) |
| dn31 | kelly-sawyer-yareham | Rhys Davids' version is inside sutta-older-en/dn-dialogues-...-vol3 |
| sn54.9 | thanissaro-dhammatalks | Bodhi not listed |
| sn22.87 | bodhi | |
| sn35.87 | bodhi | |
| an3.70 | thanissaro-dhammatalks (dhammatalks numbers it AN 3:71), thanissaro-ati | |
| an8.41 | bodhi | |
| sn42.11 | NOTHING | dhammatalks' SN 42:11 is a different sutta (Gandhabhaka), so not saved; SC lists only Sujato; Woodward Part IV (sutta-older-en) has the Bhadraka sutta |
| sn51.13 | thanissaro-dhammatalks | |
| dn21 | rhys-davids-1910 (T.W. and C.A.F. Rhys Davids via SC), thanissaro-dhammatalks (Thanissaro's is labelled an EXCERPT) | |
| sn3.8 | thanissaro-dhammatalks | |
| an3.68 | thanissaro-dhammatalks (numbered AN 3:69 there), thanissaro-ati | |
| thig1.1 | soma (bilara-data, segment-id format), thanissaro-ati | dhammatalks has no page; Mrs Rhys Davids' Psalms of the Sisters (full book) holds the poem |

Per-file provenance: `thanissaro-dhammatalks` = dhammatalks.org (CC BY-NC 4.0 stated by the site); `thanissaro-ati` = Thanissaro's Access to Insight text as hosted on SuttaCentral (private research use); `bodhi`, `horner`, `nanamoli`, `kelly-sawyer-yareham`, `rhys-davids-1910`, `suddhaso-sc-legacy` = legacy translations on SuttaCentral (copyright with translators/publishers, private research reading only, do not republish; Rhys Davids 1910 is PD); `soma`, `suddhaso` (mn20) = bilara-data, CC0.
Quirks: Horner and Bodhi SuttaCentral HTML carry stray page-number/markup fragments (e.g. 'Dhdas-bh 1Nya 1' at the start of Horner mn21): untouched. Sutta numbering differs between SuttaCentral and dhammatalks for AN 3 and SN 42; I matched by title and Pali name. SuttaCentral numbering is the file-name uid.

Older-translator coverage of the same suttas (in sutta-older-en/): DN 21 and 31 in Rhys Davids; MN in Chalmers; SN in Rhys Davids/Woodward Parts I-V; AN in Woodward/Hare Vols I-V. So every one of the 20 has at least one pre-1936 English translation in the folder.

## (4) Chinese Agama and Tibetan: looked at, nothing fetched into the corpus

Local bilara-data clone (`root/lzh/sct`, source 'Taisho Tipitaka', root text as segmented JSON): 293 files, 2,898 KB in total. It is a PARTIAL set, not all four Agamas: `sutta/ma` 15 files (172 KB: MA 1-10, 16, 31, 81, 98, 200), `sutta/sa` 70 files (123 KB, scattered SA numbers), `sutta/ea` 1 file (2 KB), `sutta/lzh-minor/lzh-iti` 140 files (267 KB), `abhidhamma` 67 files (2,331 KB: lzh-dk, sag, sg). `root/pra` 22 files (112 KB, Prakrit, PTS), `root/san/sutta` 2 files (156 KB, Sanskrit). Parallel English by Patton for ma/sa/ea/da exists in translation/en/patton (75 files, 664 KB), CC0, but none of its numbers matches the Chinese parallels of the 20 sample suttas (e.g. mn21 = MA 193, mn20 = MA 101, dn31 = DA 16/MA 135, mn87 = MA 216, mn142 = MA 180; Patton's `ma` list stops at MA 1-10, 16, 31, 81, 98, 200).

Full Chinese Agamas as open raw text: `https://raw.githubusercontent.com/cbeta-org/xml-p5/master/T/T01/T01n0001.xml` (Dirghagama, 3.1 MB), `.../T01n0026.xml` (Madhyama, 6.9 MB), `.../T02/T02n0099.xml` (Samyukta, 6.3 MB), `.../T02/T02n0125.xml` (Ekottarika, 7.5 MB), all HTTP 200 on HEAD. CBETA's own page says copyright is described at cbeta.org/copyright.php (CBETA XML-P5, TEI; I did not open that page). The whole repository page on github.com and the GitHub API are blocked by the proxy (403), only raw.githubusercontent.com works.

Pali-Chinese parallels: `https://raw.githubusercontent.com/suttacentral/sc-data/main/relationship/parallels.json` is reachable (1.5 MB), and `https://suttacentral.net/api/parallels/<uid>` works per sutta. Parallels recorded for the sample (acronym lists from the API, abridged): mn21 MA 193, EA 50.8; mn20 MA 101; mn4 EA 31.1; mn87 MA 216, EA 13.3, T 91, T 154.15; mn142 MA 180, T 84, T 202.52, T 203.50, T 212.14, T 1509.22, T 1545.178; mn144 SA 1266, = SN 35.87; sn35.87 SA 1266, T 210.36, T 213.26; sn22.87 SA 1265, EA 26.10; sn54.9 SA 809; an3.70 MA 202, SA 861-863, EA 24.6, T 87-89; an8.41 EA 43.2; sn42.11 SA 913; dn21 DA 14, MA 134, T 15, T 203.73, SA 505, SA 552; dn31 DA 16, MA 135, T 16, T 17; sn3.8 T 212.6, T 213.5, Uv 5; an3.68 EA 21.7; thig1.1 Thi Ap 3; an5.151 and an5.161 API call failed (502) after retries, not recorded.

Tibetan: `raw.githubusercontent.com/84000/data-tei/master/README.md` is reachable: 84000's TEI files are CC BY-NC-ND 3.0 (no derivatives; 'may be copied or printed for fair use, with attribution, not for commercial advantage'). The 84000 reading room (`https://read.84000.co/`) answers 200 (page not fetched). `lotsawahouse.org` answers 200. `github.com/OpenPecha*` pages are 403 through the proxy, a raw test for OpenPecha-Data/README gave 404. I did not locate a raw Kangyur or Tengyur text file with a licence I could verify; sizes unknown. The Tibetan side is therefore: 84000 (translations, ND licence), BDRC items on archive.org (`bdrc-W1FPL*`: Burmese-script Abhidhamma sub-commentaries, seen in a search, not fetched) and nothing more confirmed.

## Gaps and failures worth knowing
- github.com (the HTML site) and `api.github.com` return 403 via the proxy; `gh api` says 'GitHub access not enabled for this session' for non-granted repos; I did not request access.
- SuttaCentral API: roughly half of the calls returned 502 first time; `/api/suttas/<uid>/<author>` returns 502 when the combination does not exist, so a 502 is not always flakiness (e.g. mn21/horner failed once yet succeeded later). Authors tried that returned empty text were dropped.
- bilara-data translation/en also contains no Bodhi, Horner, Nanamoli or Walshe: those only exist as legacy SuttaCentral records. `_publication.json` lists extra English authors (davis sn, comm-team dn-a 'Sumangalavilasini', sujato-walton thag, suvira, vimalanyani) whose folders are NOT in the local clone's translation/en (only 8 authors there: anandajoti, brahmali, kelly, kovilo, patton, soma, suddhaso, sujato): whoever holds the other clone may want those; a fresh `--branch published` clone should contain them.
- The Patna Dhammapada (Anandajoti) and Kelly's Milinda and Kovilo's AN4.1/Pv exist in bilara-data but are outside this sample; not copied.
