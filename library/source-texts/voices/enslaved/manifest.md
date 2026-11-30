# Manifest: voices / enslaved (bonded, indentured, coerced labour)

Scout: voice scout seat, 24 Nov 2026. All files are plain UTF-8 `.txt`. Text is unedited except that site boilerplate (Project Gutenberg header/footer and licence) was stripped from Gutenberg-derived files. Archive.org OCR files (`drew`, `songs`, `ashbridge`) and the pdftotext file (`fra`) carry OCR/layout noise (stray characters, double spaces, running heads, page numbers); page refs are present as running heads or inline page numbers where the scan had them.
Mediation notes are `[recalled]` (from background knowledge) unless marked "opened", meaning I looked at the file.

Content warning for all files: racial slurs, dialect spellings, graphic cruelty, sexual violence, child abuse. Kept as is.

Totals: 8 sources, 11 files, about 4.0 MB (about 3,990 KB of text on disk).

---

## 1. WPA Federal Writers' Project slave narratives (4 state volumes = 4 files)

Files:
- `wpa-alabama.txt` (683 KB, complete volume)
- `wpa-florida.txt` (442 KB, complete volume)
- `wpa-texas-part1.txt` (461 KB, complete: Texas Narratives Part 1 of 4)
- `wpa-virginia.txt` (93 KB, complete volume)

- Title as given: "Slave Narratives: A Folk History of Slavery in the United States From Interviews with Former Slaves", typewritten records prepared by the Federal Writers' Project, 1936-1938, Works Progress / Work Projects Administration. Speakers: former slaves, named per interview (Alabama = Vol. I, Florida = Vol. III, Texas = Vol. XVI Part 1 [Gutenberg "Texas Part 1"], Virginia = Vol. XVII).
- Date and place: interviews 1936-1938; Alabama, Florida, Texas, Virginia. The speakers were mostly born in the 1840s-1860s, so most describe enslavement as children or adolescents, plus the first decades after emancipation.
- URL fetched: `https://archive.org/download/<id>/<file>.txt` for ids `slavenarrativesa36020gut` (Gutenberg #36020), `slavenarrativesa12297gut` (#12297), `slavenarrativesa30576gut` (#30576), `slavenarrativesa28973gut` (#28973). These are the Project Gutenberg transcriptions of the Library of Congress set. Original: loc.gov collection `slave-narratives-from-the-federal-writers-project-1936-to-1938`. The loc.gov `?fo=json` listing responded (opened) but I took the Gutenberg text rather than scraping per-item OCR.
- Licence/status: US federal government work, public domain; Gutenberg transcription under the Gutenberg licence (stripped).
- Mediation [recalled]: interviews done by FWP field workers, a large majority white in the Deep South (Alabama, Texas, Florida; Virginia relied more on Black interviewers, including Hampton and Virginia State students), under state editors who often "edited for dialect". Speakers were old people in the Depression, often dependent on white charity or relief, often speaking to a white stranger from the government (deference, withholding, nostalgia, or the reverse). Interviewers rendered speech in eye-dialect, which distorts the speaker and their words. Some interviews are paraphrase in the interviewer's third person. Selection of interviewees was by availability. Many narratives were cut, rewritten or "typed up" at state offices. Children's-eye memories, recalled 70 years later. Volumes are Gutenberg's (not the full 2,300).
- What not to expect: no systematic sampling; little on the inner life that is not performed for a white listener; few voices of those who died young; no unmediated writing.
- Opened evidence: file headers, interviewer lines (e.g. grep found "Interviewer" 8 times in Alabama, 2 Florida, 1 Texas, 0 Virginia, so the files do not always name the interviewer), transcriber's note "Original spelling has been maintained".

## 2. The Refugee: narratives of fugitive slaves in Canada (Benjamin Drew, 1856)

- File: `drew-refugee-1856.txt` (709 KB, complete OCR of the scan; ends with publisher's advertisements).
- Title as given: "A North-Side View of Slavery. The Refugee: or, The Narratives of Fugitive Slaves in Canada. Related by Themselves, with an Account of the History and Condition of the Colored Population of Upper Canada." Compiler: Benjamin Drew, Boston, 1856. Roughly 100+ named speakers (Contents opened: St. Catharines, Toronto, Hamilton, Galt, London, Queen's Bush, Chatham, Buxton, Dresden, Windsor, Sandwich, Amherstburg, Colchester, Gosfield, etc.), each a short interview.
- Date and place: interviews summer 1855, Ontario (then Canada West).
- URL: `https://archive.org/download/northsideviewofs00drew/northsideviewofs00drew_djvu.txt`.
- Licence/status: public domain (1856).
- Mediation [recalled]: Drew, a white abolitionist, interviewed people who had escaped to Canada, taking notes by hand and writing them up in the first person, with names sometimes withheld or changed to protect relatives. He is said to have tidied dialect and grammar (so not phonetic, unlike the WPA volumes). Speakers were free and self-selected survivors who knew the audience was Northern abolitionists, so the narratives tilt to atrocity and escape. No view from those who stayed. Running heads and OCR noise.
- What not to expect: no long continuous narratives; no women's long testimony beyond short entries; the framing text (Drew's introduction) is mixed in.

## 3. The History of Mary Prince, a West Indian Slave, Related by Herself (1831)

- File: `mary-prince-1831.txt` (147 KB, complete, including the editor's Supplement by Thomas Pringle and the appended Narrative of Louis Asa-Asa, a Captured African).
- Speaker: Mary Prince, born in Bermuda c. 1788, enslaved in Bermuda, the Turks Islands, Antigua, and taken to London in 1828. Edited by Thomas Pringle; transcribed by Susanna Strickland [recalled].
- Date and place: published London/Edinburgh 1831; Caribbean and England.
- URL: `https://archive.org/download/thehistoryofmary17851gut/17851.txt` (Gutenberg #17851).
- Licence: public domain; Gutenberg licence stripped.
- Mediation [recalled]: dictated to an amanuensis, edited by an abolitionist secretary, published by the Anti-Slavery Society during the 1830s campaign; included as evidence in two libel suits. The voice is lightly Standard-English-ised; omitted parts are likely sexual matters. Opened: Preface by the editor and Supplement are in the file and plainly frame the text.
- What not to expect: not a diary; it is shaped for a political audience; the Supplement and Asa-Asa are third-party or ghost-framed.

## 4. Biography of Mahommah G. Baquaqua (Samuel Moore, 1854)

- File: `baquaqua-1854.txt` (137 KB, complete; includes the DocSouth/UNC electronic-edition header block at the top, left in).
- Title as given: "Biography of Mahommah G. Baquaqua, a Native of Zoogoo, in the Interior of Africa ... Written and Revised from His Own Words, by Samuel Moore."
- Speaker: Baquaqua, a Muslim from the Djougou region (modern Benin), enslaved in West Africa, shipped to Pernambuco, Brazil, escaped in New York in 1847, later in Haiti and Canada.
- Date and place: published Detroit 1854; West Africa, Brazil, USA, Haiti.
- URL: `https://archive.org/download/samuel-moore-biography-of-mahommah-baquaqua-1854/Samuel%20Moore%20-%20Biography%20of%20Mahommah%20Baquaqua%20(1854)_djvu.txt` (UNC Documenting the American South transcription, 2001; the same item holds Portuguese editions, not fetched).
- Licence: public domain (1854); transcription by Apex Data Services for UNC-CH (header opened).
- Mediation [recalled]: Moore, a white abolitionist editor in Detroit, wrote it from Baquaqua's spoken English (learned in the US and Haiti), "revised" it, and added Africa-description chapters. Baquaqua's authorship is probably partial. Opened: title page shows the "written and revised from his own words" claim. The only first-person account of Brazilian slavery of its type in English.
- What not to expect: the African ethnography chapters are shaped by Moore's questions; Baquaqua's Baptist missionary conversion is foregrounded.

## 5. The Interesting Narrative of Olaudah Equiano, or Gustavus Vassa, the African, Written by Himself (1789)

- File: `equiano-1789.txt` (441 KB, complete, Gutenberg edition with the 1789 front matter, subscribers' list and letters).
- Speaker: Olaudah Equiano, enslaved as a child (c. 1745-1766) in West Africa [his account], Barbados, Virginia, then at sea with a naval officer and a Quaker merchant; bought his own freedom in 1766.
- Date and place: London, 1789; Atlantic, Caribbean, Mediterranean, Arctic, England.
- URL: `https://archive.org/download/theinterestingna15399gut/15399.txt` (Gutenberg #15399).
- Licence: public domain; Gutenberg licence stripped.
- Mediation [recalled]: published by subscription during the abolition campaign; text was possibly polished by friends; scholarship disputes whether he was born in Africa or South Carolina (baptism record), so the opening chapters may be borrowed travel literature. Not opened beyond the headers.
- What not to expect: a self-fashioned autobiography by an exceptional man who became free; written in classical register. Not "everyday" life of those who stayed enslaved.

## 6. Slave Songs of the United States (Allen, Ware, Garrison, 1867)

- File: `slave-songs-of-the-us-1867.txt` (220 KB, complete OCR of the Smithsonian scan; musical notation lost, text and annotations kept).
- Compilers: William Francis Allen, Charles Pickard Ware, Lucy McKim Garrison. Songs collected 1862-1867, mostly in the South Carolina Sea Islands (Port Royal), with some from Virginia, Georgia, Louisiana and Tennessee.
- URL: `https://archive.org/download/slavesongsofunit00alle/slavesongsofunit00alle_djvu.txt`.
- Licence: public domain (1867).
- Mediation [recalled]: Northern white abolitionists and Freedmen's-Aid teachers notated what they heard, often by ear and by asking singers; they chose songs, standardised spelling, and sometimes reordered verses. Dialect rendering is theirs. Opened: the compilers' introduction and notes ("half-barbarous people", per the text) show the condescension, and the sections are headed by their own classification.
- What not to expect: songs, not narratives; no author names for singers; the sacred bias of what collectors were willing to record.

## 7. Elizabeth Ashbridge, "Some Account of the Forepart of the Life" (written by her own hand; published edition "Quaker Grey", 1904)

- File: `ashbridge-quaker-grey.txt` (113 KB, complete OCR of the 1904 Astolat Press edition, with A. C. Curtis's introduction and addenda).
- Speaker: Elizabeth Ashbridge (1713-1755), an Englishwoman who fled to America in 1732 as an indentured servant, bought from the ship's captain, served in New York, married, became a Quaker preacher; died in Ireland.
- URL: `https://archive.org/download/someaccountoffor00ashbuoft/someaccountoffor00ashbuoft_djvu.txt`.
- Licence: public domain (the author died 1755; 1904 edition).
- Mediation [recalled]: she wrote it for Quaker use; the manuscript circulated and was printed (1774) and edited by Friends; the 1904 editor says the text follows a copy of her own manuscript (opened, introduction). Religious framing (conversion arc). Opened: the OCR shows the indenture passages (e.g. the captain getting an indenture for her).
- What not to expect: religious testimony, not labour documentation; indenture is a few chapters inside a longer life.

## 8. Protecting migrant workers from exploitation in the EU: workers' perspectives (EU Agency for Fundamental Rights, 2019)

- File: `fra-2019-migrant-workers-exploitation.txt` (568 KB, complete, pdftotext -layout; quotes from workers appear throughout as indented text).
- Authors: FRA (European Union Agency for Fundamental Rights); fieldwork with 237 exploited workers (EU nationals who moved within the EU and third-country nationals; many sectors, across several member states).
- Date and place: 2019, Luxembourg; fieldwork in the EU in 2017 (opened: 1198-1199, 5903; corrected 28 Nov by night 18).
- URL: `https://fra.europa.eu/sites/default/files/fra_uploads/fra-2019-severe-labour-exploitation-workers-perspectives_en.pdf`.
- Licence: "Reproduction is authorised provided the source is acknowledged" (opened, copyright page); © FRA 2019.
- Mediation: opened, the report states interviews were with 237 workers; [recalled] that interviewers were researchers, interviews were translated, and workers were reached through NGOs, unions, and shelters. So the voices skew to those who found help or who were willing to talk, and quotes were selected by the authors to illustrate findings. Mixed with extensive analysis, tables and policy text.
- What not to expect: not first-person narratives; quotes are short fragments inside analysis; "severe labour exploitation", which is not always legal slavery.

---

## Valuable, not fetched

- Report of the Commission sent by China to ascertain the condition of Chinese coolies in Cuba (1876): hundreds of depositions by indentured "coolies". The text itself is public domain, but the only archive.org copies I found (`chineseemigratio0000vari`, 1970 reprint; `cubacommissionre0000unse`, 1993 Johns Hopkins edition) are access-restricted lending copies (metadata opened: `access-restricted-item: true`). I did not try to bypass that. No open 1876 scan located. Google Books API returned a daily quota error; HathiTrust gave 403.
- Totaram Sanadhya, "My Twenty-One Years in the Fiji Islands" (1914; indentured Indian labourer in Fiji): the English text found (`mytwentyoneyears00tota`, `mytwentyoneyearsinthefijiislandstotaramsanadhya`) is the Fiji Museum translation by Kelly and Singh, copyright 2003 (opened, title page), so not fetched. The 1914 Hindi original is not translated openly [recalled].
- Fisk University "Unwritten History of Slavery" (1929-1930 interviews; Black interviewers such as Ophelia Settle Egypt and Charles S. Johnson): only a 1968 reprint on archive.org (`unwrittenhistory0000fisk`), lending copy, in copyright status unclear. Valuable because Black interviewers produce a different register than WPA. Not fetched.
- HRW "Hidden Chains" (2018; Thai fishing forced labour; 248 interviews): HRW copyright, free to read; not fetched because brief prefers open licence and FRA covers the modern case. Worth fetching if more modern testimony is wanted.
- Anti-Slavery Commissioner (UK) "Voices" survivor-testimony database/report (`antislaverycommissioner.co.uk`): downloaded the 1.4 MB PDF (93 KB text) but did not save it; it is guidance about using testimony and not testimony; the underlying database is separate and I did not locate its licence.

## Found but not fetched (easy to add later)

Harriet Jacobs, *Incidents in the Life of a Slave Girl* (Gutenberg #11030, `incidentsintheli11030gut`); Frederick Douglass (many Archive and Gutenberg copies); Moses Grandy (`narrativeoftheli15036gut`); Moses Roper (`narrativeofadven00rope_1`); James Hardy Vaux, *Memoirs* (convict transported to New South Wales, 1819; `memoirsofjamesha02vaux` vol. II, 365 KB; `memoirsjameshar01vauxgoog` both vols, 790 KB). Vaux was fetched and then dropped from the folder as a swindler's self-justifying memoir that reads less as testimony about coerced labour than I wanted; reconsider if convict voices are wanted.

## Could not get / gaps

- Roman or Greek slave inscriptions and epitaphs in open English translation: not found. Wikisource API returned a rate-limit error; EDH and similar databases are Latin-only. Biggest gap.
- Pre-modern non-Atlantic voices (Indian Ocean, Islamic world, Cape Colony slave court testimony, Russian serfs, Ottoman): none fetched.
- Indentured Indian, Chinese and Pacific labourers speaking for themselves in open text: blocked by copyright (Sanadhya) or access restriction (Cuba Commission).
- Children: WPA speakers are mostly recalling childhood, but no source here records a child or teenager speaking at the time.
- Gutenberg's own host was not tried; all Gutenberg texts came from archive.org mirrors. `sacred-texts.com`, `ctext.org` and Old Bailey were not tried. Library of Congress item pages returned JSON (opened) but I did not pull per-item OCR.
