# Inbox manifest: sources Mars downloaded by hand, 25 Nov 2026

Text extracted from the 99 files in `E:\Work\existence-raw-sources-inbox` over two passes (88 files, then 11 added later the same day). Originals were not touched. Digital PDFs went through `pdftotext`; scanned PDFs (or ones with a garbled text layer) were OCR'd locally with Tesseract 5.4 through PyMuPDF at 200 dpi, using the English model only (no Latin, French or Italian language data installed, so accents and ligatures in the Latin and French scans are partly garbled). Each `.txt` starts with a three-line header (source file name, identified work). Page breaks are form feeds.

Placement: `ideologies/` holds the primary texts of political and social thought (WANTED-SOURCES section 5, plus Deaton, Sen, Nussbaum, Ostrom and similar); `modern/` holds journal papers, NBER papers, NICE guidelines, Cochrane and Frankl. The repo is private; most of the books are in copyright, so this folder must be pruned before the repo ever goes public. The matching PDFs, renamed to the same slugs, are outside git in `E:\Work\existence-raw-sources\pdf\`. Non-English texts keep a language code in the slug (-de, -la, -es, -fr).

Quality key: **good** = text layer read cleanly. **OCR** = scanned, OCR text, spot-checked only. **partial/other version** = the file is not the full or final text of the work named; see note. **failed** = no usable text. **duplicate** = byte-identical to another file.

| Original filename | Identified work | Year | Output path | Words | Quality | Note |
|---|---|---|---|---|---|---|
| 0094582X15611126.pdf | Caria & Dominguez, Ecuador's Buen vivir: A New Ideology for Development (Latin American Perspectives) | 2016 | `corpus/source-texts/modern/caria-dominguez-ecuadors-buen-vivir-new-ideology-for-development-2016.txt` | 8,331 | good |  |
| 0140-67362993068-K.pdf | Marmot et al., Health inequalities among British civil servants: the Whitehall II study (Lancet) | 1991 | `corpus/source-texts/modern/marmot-whitehall-ii-health-inequalities-british-civil-servants-1991.txt` | 5,083 | good |  |
| 14Thomas-Piketty.pdf | Piketty, Capital in the Twenty-First Century (Goldhammer transl.) | 2014 | `corpus/source-texts/ideologies/piketty-capital-in-the-twenty-first-century-2014.txt` | 258,086 | good | in copyright |
| 1891-leo-xiii-rerum-novarum.pdf | Leo XIII, Rerum Novarum (GERMAN text, DAKS edition) | 1891 | `corpus/source-texts/ideologies/leo-xiii-rerum-novarum-1891-de.txt` | 13,424 | good | German, not English |
| 1931-pius-xi-quadragesimo-anno.pdf | Pius XI, Quadragesimo Anno (GERMAN text, DAKS edition) | 1931 | `corpus/source-texts/ideologies/pius-xi-quadragesimo-anno-1931-de.txt` | 18,063 | good | German, not English |
| 1_x_senDevelopmentasFreedom-_compressed.pdf | Sen, Development as Freedom (51-page excerpt only) | 1999 | `corpus/source-texts/ideologies/sen-development-as-freedom-1999-partial.txt` | 13,363 | partial/other version | superseded by sen-development-as-freedom-1999 (full text, second pass); kept for the record |
| 2-tanzania-s0019634.pdf | TANU, The Arusha Declaration and TANU's Policy on Socialism and Self-Reliance | 1967 | `corpus/source-texts/ideologies/tanu-arusha-declaration-1967.txt` | 10,897 | OCR | scanned; OCR |
| 4.+Macintyre.pdf | MacIntyre, After Virtue (3rd ed.) | 1981 | `corpus/source-texts/ideologies/macintyre-after-virtue-3rd-edition-2007.txt` | 139,201 | good | in copyright; 3rd ed. 2007 |
| antenatal-and-postnatal-mental-health-clinical-management-and-service-guidance-pdf-35109869806789.pdf | NICE CG192, Antenatal and postnatal mental health (updated 2020) | 2014 | `corpus/source-texts/modern/nice-cg192-antenatal-postnatal-mental-health-2014.txt` | 12,261 | good |  |
| autism-spectrum-disorder-in-adults-diagnosis-and-management-pdf-35109567475909.pdf | NICE CG142, Autism spectrum disorder in adults (updated 2021) | 2012 | `corpus/source-texts/modern/nice-cg142-autism-spectrum-disorder-in-adults-2012.txt` | 10,410 | good |  |
| Bakunin - God and the State.pdf | Bakunin, God and the State (Dover 1970 ed.) | 1882 | `corpus/source-texts/ideologies/bakunin-god-and-the-state-1882.txt` | 34,043 | good |  |
| berlin-isaiah_two-concepts-of-liberty-1958-oct.pdf | Berlin, Two Concepts of Liberty | 1958 | `corpus/source-texts/ideologies/berlin-two-concepts-of-liberty-1958.txt` | 23,632 | OCR | scanned; OCR |
| bipolar-disorder-assessment-and-management-pdf-35109814379461.pdf | NICE CG185, Bipolar disorder: assessment and management (updated 2025) | 2014 | `corpus/source-texts/modern/nice-cg185-bipolar-disorder-2014.txt` | 11,735 | good |  |
| bmj.a2338.full.pdf | Fowler & Christakis, Dynamic spread of happiness in a large social network (BMJ) | 2008 | `corpus/source-texts/modern/fowler-christakis-dynamic-spread-of-happiness-bmj-2008.txt` | 8,441 | good |  |
| Caliban and the Witch.pdf | Federici, Caliban and the Witch | 2004 | `corpus/source-texts/ideologies/federici-caliban-and-the-witch-2004.txt` | 106,094 | good | in copyright |
| Capital-Volume-I.pdf | Marx, Capital Vol. I (1887 English ed.) | 1867 | `corpus/source-texts/ideologies/marx-capital-volume-1-1867.txt` | 351,240 | good |  |
| capitalism and freedom - Milton Friedman.pdf | Friedman, Capitalism and Freedom | 1962 | `corpus/source-texts/ideologies/friedman-capitalism-and-freedom-1962.txt` | 74,177 | good | in copyright |
| ccpr.pdf | UN, International Covenant on Civil and Political Rights | 1966 | `corpus/source-texts/ideologies/un-international-covenant-civil-political-rights-1966.txt` | 7,040 | good |  |
| CD007407.pdf | Williams, Fisher, Hearn & Eccleston, Psychological therapies for chronic pain (Cochrane CD007407) | 2020 | `corpus/source-texts/modern/williams-eccleston-cochrane-psychological-therapies-chronic-pain-2020.txt` | 70,678 | good |  |
| cescr.pdf | UN, International Covenant on Economic, Social and Cultural Rights | 1966 | `corpus/source-texts/ideologies/un-international-covenant-economic-social-cultural-rights-1966.txt` | 3,682 | good |  |
| Chibanda_revision_with_edits changes accepted.pdf | Chibanda et al., Friendship Bench RCT (JAMA 2016; author manuscript, not typeset paper) | 2016 | `corpus/source-texts/modern/chibanda-friendship-bench-zimbabwe-rct-2016-manuscript.txt` | 6,379 | partial/other version | author manuscript |
| creating-capabilities-the-human-development-approach-0674050541-9780674050549-0674061209-9780674061200_compress.pdf | Nussbaum, Creating Capabilities | 2011 | `corpus/source-texts/ideologies/nussbaum-creating-capabilities-2011.txt` | 69,284 | good | in copyright |
| dementia-assessment-management-and-support-for-people-living-with-dementia-and-their-carers-pdf-1837760199109.pdf | NICE NG97, Dementia: assessment, management and support | 2018 | `corpus/source-texts/modern/nice-ng97-dementia-2018.txt` | 10,830 | good |  |
| democracy_in_america_vol_1.pdf | Tocqueville, Democracy in America vol. 1 (Liberty Fund bilingual ed., Schleifer transl.) | 1835 | `corpus/source-texts/ideologies/tocqueville-democracy-in-america-vol-1-1835.txt` | 162,651 | partial/other version | PDF is itself an excerpt: it ends at the end of Part I (ch. 8, Of the Federal Constitution; bookmark 'End of the Volume, p. 276' is the last PDF page 419). Extraction was not cut. Part II is missing; see the French tome 1 (second pass) |
| depression-in-adults-pdf-58302785221.pdf | NICE QS8, Depression in adults quality standard (updated 2023) | 2011 | `corpus/source-texts/modern/nice-qs8-depression-in-adults-quality-standard-2011.txt` | 7,043 | good |  |
| depression-in-adults-treatment-and-management-pdf-66143832307909.pdf | NICE NG222, Depression in adults: treatment and management | 2022 | `corpus/source-texts/modern/nice-ng222-depression-in-adults-treatment-2022.txt` | 24,697 | good |  |
| depression-in-adults-with-a-chronic-physical-health-problem-recognition-and-management-pdf-975744316357.pdf | NICE CG91, Depression in adults with a chronic physical health problem | 2009 | `corpus/source-texts/modern/nice-cg91-depression-with-chronic-physical-health-problem-2009.txt` | 10,770 | good |  |
| depression-in-children-and-young-people-identification-and-management-pdf-66141719350981.pdf | NICE NG134, Depression in children and young people | 2019 | `corpus/source-texts/modern/nice-ng134-depression-in-children-and-young-people-2019.txt` | 13,378 | good |  |
| do-socioeconomic-differences-in-mortality-persist-after-3vj64eocyw.pdf | Marmot & Shipley, Do socioeconomic differences in mortality persist after retirement? 25 year follow up of civil servants from the first Whitehall study (BMJ) | 1996 | `corpus/source-texts/modern/marmot-shipley-socioeconomic-differences-mortality-after-retirement-whitehall-bmj-1996.txt` | 4,322 | OCR | scanned 4-page PDF; OCR; two-column layout interleaved, page 1 starts at the references |
| easterlin-et-al-2010-the-happiness-income-paradox-revisited.pdf | Easterlin et al., The happiness-income paradox revisited (PNAS) | 2010 | `corpus/source-texts/modern/easterlin-et-al-happiness-income-paradox-revisited-pnas-2010.txt` | 5,465 | good |  |
| easterlin-et-al-2012-china-s-life-satisfaction-1990-2010.pdf | Easterlin et al., China's life satisfaction, 1990-2010 (PNAS) | 2012 | `corpus/source-texts/modern/easterlin-et-al-china-life-satisfaction-1990-2010-pnas-2012.txt` | 6,359 | good |  |
| Economic-Philosophic-Manuscripts-1844.pdf | Marx, Economic and Philosophic Manuscripts of 1844 | 1844 | `corpus/source-texts/ideologies/marx-economic-and-philosophic-manuscripts-1844.txt` | 55,135 | good |  |
| Emma Goldman- Anarchism and Other Essays.pdf | Goldman, Anarchism and Other Essays | 1910 | `corpus/source-texts/ideologies/goldman-anarchism-and-other-essays-1910.txt` | 67,970 | good |  |
| eng.pdf | UN, Universal Declaration of Human Rights | 1948 | `corpus/source-texts/ideologies/un-universal-declaration-of-human-rights-1948.txt` | 1,779 | good |  |
| Fanon_Frantz_The_Wretched_of_the_Earth_1963.pdf | Fanon, The Wretched of the Earth (Farrington transl., 1963 ed.) | 1961 | `corpus/source-texts/ideologies/fanon-wretched-of-the-earth-1961.txt` | 100,211 | good | in copyright |
| Great_Transformation.pdf | Polanyi, The Great Transformation | 1944 | `corpus/source-texts/ideologies/polanyi-the-great-transformation-1944.txt` | 138,688 | good | in copyright |
| hind_swaraj.pdf | Gandhi, Hind Swaraj or Indian Home Rule | 1909 | `corpus/source-texts/ideologies/gandhi-hind-swaraj-1909.txt` | 32,558 | good |  |
| Hunger_and_Public_Action.pdf | Dreze & Sen, Hunger and Public Action | 1989 | `corpus/source-texts/ideologies/dreze-sen-hunger-and-public-action-1989.txt` | 186,643 | OCR | scanned; OCR |
| Illich_Ivan_Tools_for_Conviviality_1975.pdf | Illich, Tools for Conviviality | 1973 | `corpus/source-texts/ideologies/illich-tools-for-conviviality-1973.txt` | 42,576 | good | in copyright |
| In a Different Voice - Carol Gilligan.pdf | Gilligan, In a Different Voice | 1982 | `corpus/source-texts/ideologies/gilligan-in-a-different-voice-1982.txt` | 80,828 | good | in copyright |
| j.brat.2005.06.006.pdf | Hayes, Luoma, Bond, Masuda & Lillis, ACT: Model, processes and outcomes (Behaviour Research and Therapy) | 2006 | `corpus/source-texts/modern/hayes-et-al-acceptance-and-commitment-therapy-model-processes-outcomes-2006.txt` | 17,351 | good |  |
| jama.294.5.602.pdf | Porter & Haslam, Predisplacement and postdisplacement factors associated with mental health of refugees and IDPs (JAMA) | 2005 | `corpus/source-texts/modern/porter-haslam-refugee-mental-health-meta-analysis-jama-2005.txt` | 9,274 | good |  |
| jamapsychiatry.2014.3039.pdf | Linehan et al., DBT for high suicide risk in BPD: RCT and component analysis (JAMA Psychiatry) | 2015 | `corpus/source-texts/modern/linehan-et-al-dbt-high-suicide-risk-bpd-jama-psychiatry-2015.txt` | 6,907 | good |  |
| kahneman-deaton-2010-high-income-improves-evaluation-of-life-but-not-emotional-well-being.pdf | Kahneman & Deaton, High income improves evaluation of life but not emotional well-being (PNAS) | 2010 | `corpus/source-texts/modern/kahneman-deaton-high-income-evaluation-not-emotional-wellbeing-pnas-2010.txt` | 5,285 | good |  |
| Kant-Groundwork-ng0pby.pdf | Kant, Groundwork of the Metaphysics of Morals (Cambridge Texts ed.) | 1785 | `corpus/source-texts/ideologies/kant-groundwork-of-the-metaphysics-of-morals-1785.txt` | 52,966 | good |  |
| Lags_and_Leads_in_Life_Satisfaction_A_Test_of_the_Baseline_Hypothesis.pdf | Clark, Diener, Georgellis & Lucas, Lags and Leads in Life Satisfaction (CEP DP 836; working-paper version of the Economic Journal 2008 article) | 2007 | `corpus/source-texts/modern/clark-diener-georgellis-lucas-lags-and-leads-life-satisfaction-cep-2007.txt` | 10,040 | partial/other version | working paper, not the journal version |
| LockeJohnSECONDTREATISE1690.pdf | Locke, Second Treatise of Government (Gutenberg) | 1690 | `corpus/source-texts/ideologies/locke-second-treatise-of-government-1690.txt` | 59,690 | good |  |
| Love's Labor_ Essays on Women, Equality an - Eva Feder Kittay.pdf | Kittay, Love's Labor: Essays on Women, Equality and Dependency | 1999 | `corpus/source-texts/ideologies/kittay-loves-labor-1999.txt` | 116,240 | OCR | scanned; OCR |
| mans-search-for-meaning.pdf | Frankl, Man's Search for Meaning (4th ed.) | 1959 | `corpus/source-texts/modern/frankl-mans-search-for-meaning-1959.txt` | 46,098 | good | in copyright |
| MarshallCitizenship.pdf | T.H. Marshall, Citizenship and Social Class (8-page excerpt) | 1950 | `corpus/source-texts/ideologies/marshall-citizenship-and-social-class-1950-excerpt.txt` | 3,733 | OCR | scanned; OCR; excerpt only; superseded by marshall-citizenship-and-social-class-1950-pluto-1992 (second pass) |
| martha-c-nussbaum-creating-capabilities-the-human-1z56ixqk0b.pdf | Magni, review of Nussbaum's Creating Capabilities (a REVIEW, not the book) | 2012 | `corpus/source-texts/modern/magni-review-of-nussbaum-creating-capabilities.txt` | 2,018 | partial/other version | secondary source |
| Marx_Critque_of_the_Gotha_Programme.pdf | Marx, Critique of the Gotha Programme | 1875 | `corpus/source-texts/ideologies/marx-critique-of-the-gotha-programme-1875.txt` | 8,590 | good |  |
| mental-health-problems-in-people-with-learning-disabilities-prevention-assessment-and-management-pdf-1837513295557.pdf | NICE NG54, Mental health problems in people with learning disabilities | 2016 | `corpus/source-texts/modern/nice-ng54-mental-health-learning-disabilities-2016.txt` | 9,146 | good |  |
| Mill, On Liberty.pdf | Mill, On Liberty | 1859 | `corpus/source-texts/ideologies/mill-on-liberty-1859.txt` | 48,352 | good |  |
| Moral Boundaries_ A Political Argument for - Joan C. Tronto.pdf | Tronto, Moral Boundaries | 1993 | `corpus/source-texts/ideologies/tronto-moral-boundaries-1993.txt` | 81,734 | good | in copyright |
| NEJMoa1000678.pdf | Temel et al., Early palliative care for metastatic NSCLC (NEJM) | 2010 | `corpus/source-texts/modern/temel-et-al-early-palliative-care-lung-cancer-nejm-2010.txt` | 7,424 | good |  |
| NEJMsa066082.pdf | Christakis & Fowler, The spread of obesity in a large social network (NEJM) | 2007 | `corpus/source-texts/modern/christakis-fowler-spread-of-obesity-social-network-nejm-2007.txt` | 6,598 | good |  |
| NEJMsa0706154.pdf | Christakis & Fowler, The collective dynamics of smoking in a large social network (NEJM) | 2008 | `corpus/source-texts/modern/christakis-fowler-collective-dynamics-of-smoking-nejm-2008.txt` | 6,424 | good |  |
| NEJMsa1103216.pdf | Ludwig et al., Neighborhoods, obesity, and diabetes: a randomized social experiment (NEJM) | 2011 | `corpus/source-texts/modern/ludwig-et-al-neighborhoods-obesity-diabetes-nejm-2011.txt` | 8,020 | good |  |
| ostrom_1990.pdf | Ostrom, Governing the Commons | 1990 | `corpus/source-texts/ideologies/ostrom-governing-the-commons-1990.txt` | 134,590 | good | in copyright |
| Peter Kropotkin - The Conquest of Bread_0.pdf | Kropotkin, The Conquest of Bread | 1892 | `corpus/source-texts/ideologies/kropotkin-the-conquest-of-bread-1892.txt` | 153,297 | good |  |
| Peter Kropotkin- Mutual Aid.pdf | Kropotkin, Mutual Aid: A Factor of Evolution | 1902 | `corpus/source-texts/ideologies/kropotkin-mutual-aid-1902.txt` | 103,940 | good |  |
| pnas.201207683.pdf | Knight, Economic growth and the human lot (PNAS commentary on Easterlin et al. 2012) | 2012 | `corpus/source-texts/modern/knight-economic-growth-and-the-human-lot-pnas-2012.txt` | 1,354 | good |  |
| pnas.202208661.pdf | Killingsworth, Kahneman & Mellers, Income and emotional well-being: A conflict resolved (PNAS) | 2023 | `corpus/source-texts/modern/killingsworth-kahneman-mellers-income-emotional-wellbeing-conflict-resolved-pnas-2023.txt` | 4,940 | good |  |
| Proudhon - What is Property.pdf | Proudhon, What is Property? (Tucker transl., 1876) | 1840 | `corpus/source-texts/ideologies/proudhon-what-is-property-1840.txt` | 162,734 | good |  |
| rawls99.pdf | Rawls, A Theory of Justice (revised ed.) | 1971 | `corpus/source-texts/ideologies/rawls-a-theory-of-justice-1971-rev-1999.txt` | 251,832 | good | in copyright |
| revfrance.pdf | Burke, Reflections on the Revolution in France | 1790 | `corpus/source-texts/ideologies/burke-reflections-on-the-revolution-in-france-1790.txt` | 99,070 | good |  |
| RIGHTS-OF-NATURE-IN-THE-CONSTITUTIONS-OF-ECUADOR-AND-BOLIVIA._Fuschi.pdf | Fuschi, Rights of nature in the constitutions of Ecuador and Bolivia (Ambiente Diritto, fasc. 2/2023); NOT the constitutions themselves | 2023 | `corpus/source-texts/modern/fuschi-rights-of-nature-ecuador-bolivia-buen-vivir-2023.txt` | 10,741 | good | secondary source; constitutions came in separately in the second pass; year corrected from 2013 to 2023 |
| Road to serfdom.pdf | Hayek, The Road to Serfdom (Reader's Digest condensed version, IEA 2005 ed.) with The Intellectuals and Socialism | 1945 | `corpus/source-texts/ideologies/hayek-road-to-serfdom-condensed-1945.txt` | 30,750 | partial/other version | condensed version only; superseded by hayek-road-to-serfdom-1944 (full book, second pass) |
| Robert Nisbet The Quest for Community.pdf | Nisbet, The Quest for Community (Community and Power ed.) | 1953 | `corpus/source-texts/ideologies/nisbet-community-and-power-quest-for-community-1953.txt` | 103,491 | good | in copyright |
| s0140-67362904244-x.pdf | Marmot et al., Contribution of job control and other risk factors to social variations in CHD incidence (Lancet) | 1997 | `corpus/source-texts/modern/marmot-et-al-job-control-coronary-heart-disease-whitehall-ii-lancet-1997.txt` | 5,188 | good |  |
| S0140-67362930934-1.pdf | Charlson et al., New WHO prevalence estimates of mental disorders in conflict settings (Lancet) | 2019 | `corpus/source-texts/modern/charlson-et-al-who-prevalence-mental-disorders-conflict-settings-lancet-2019.txt` | 6,107 | good |  |
| s0749-37972900017-8.pdf | Felitti et al., Relationship of childhood abuse and household dysfunction to leading causes of death in adults: the ACE Study (Am J Prev Med) | 1998 | `corpus/source-texts/modern/felitti-et-al-ace-study-childhood-abuse-household-dysfunction-1998.txt` | 8,542 | good |  |
| s41598-019-44097-3.pdf | White et al., Spending at least 120 minutes a week in nature (Scientific Reports) | 2019 | `corpus/source-texts/modern/white-et-al-120-minutes-a-week-in-nature-sci-rep-2019.txt` | 9,067 | good |  |
| s44220-025-00423-5.pdf | Global Flourishing Study: Study Profile and Initial Results on Flourishing (Nature Mental Health) | 2025 | `corpus/source-texts/modern/vanderweele-et-al-global-flourishing-study-profile-nature-mental-health-2025.txt` | 16,365 | good |  |
| science.1224648.pdf | Ludwig et al., Neighborhood effects on the long-term well-being of low-income adults (Science) | 2012 | `corpus/source-texts/modern/ludwig-et-al-neighborhood-effects-long-term-wellbeing-low-income-adults-science-2012.txt` | 7,124 | good |  |
| Seeing Like a State - James C. Scott.pdf | Scott, Seeing Like a State | 1998 | `corpus/source-texts/ideologies/scott-seeing-like-a-state-1998.txt` | 193,706 | good | in copyright |
| Simone-de-Beauvoir-The-Second-Sex-Jonathan-Cape-1956.pdf | Beauvoir, The Second Sex (Jonathan Cape ed.) | 1949 | `corpus/source-texts/ideologies/beauvoir-the-second-sex-1949.txt` | 324,209 | OCR | scanned; OCR |
| selfharm-assessment-management-and-preventing-recurrence-pdf-66143837346757.pdf | NICE NG225, Self-harm: assessment, management and preventing recurrence | 2022 | `corpus/source-texts/modern/nice-ng225-self-harm-2022.txt` | 20,319 | good |  |
| shklar-liberalism-of-fear.pdf | Shklar, The Liberalism of Fear (in Rosenblum ed., Liberalism and the Moral Life) | 1989 | `corpus/source-texts/ideologies/shklar-the-liberalism-of-fear-1989.txt` | 7,803 | OCR (garbled layer replaced) | text layer garbled; OCR |
| SmithA_MoralSentiments_p.pdf | Smith, The Theory of Moral Sentiments (6th ed. 1790) | 1759 | `corpus/source-texts/ideologies/smith-theory-of-moral-sentiments-1759.txt` | 161,164 | good |  |
| the-three-worlds-of-welfare-capitalism-1990.pdf | Esping-Andersen, The Three Worlds of Welfare Capitalism | 1990 | `corpus/source-texts/ideologies/esping-andersen-three-worlds-of-welfare-capitalism-1990.txt` | 90,662 | good | in copyright |
| Unconfirmed 325007.crdownload | Deaton, The Great Escape (file was named .crdownload but is a complete PDF) | 2013 | `corpus/source-texts/ideologies/deaton-the-great-escape-2013.txt` | 114,948 | good | in copyright |
| w18772.pdf | Ludwig et al., Long-term neighborhood effects on low-income families: evidence from Moving to Opportunity (NBER w18772) | 2012 | `corpus/source-texts/modern/ludwig-et-al-long-term-neighborhood-effects-mto-nber-w18772-2012.txt` | 19,115 | good |  |
| w21156.pdf | Chetty, Hendren & Katz, Effects of exposure to better neighborhoods on children (NBER w21156) | 2015 | `corpus/source-texts/modern/chetty-hendren-katz-effects-better-neighborhoods-children-mto-nber-w21156-2015.txt` | 35,731 | good |  |
| Wealth-Nations.pdf | Smith, An Inquiry into the Nature and Causes of the Wealth of Nations | 1776 | `corpus/source-texts/ideologies/smith-wealth-of-nations-1776.txt` | 384,970 | good |  |
| wollstonecraft1792.pdf | Wollstonecraft, A Vindication of the Rights of Woman (Bennett modernized ed.) | 1792 | `corpus/source-texts/ideologies/wollstonecraft-vindication-of-the-rights-of-woman-1792.txt` | 69,313 | good |  |
| wps.21069.pdf | Cuijpers et al., CBT vs control conditions, other psychotherapies, pharmacotherapies for depression: 409 trials (World Psychiatry) | 2023 | `corpus/source-texts/modern/cuijpers-et-al-cbt-vs-control-conditions-409-trials-world-psychiatry-2023.txt` | 7,735 | good |  |
| Amartya-Sens-Development-as-Freedom.pdf | Sen, Development as Freedom (full book) | 1999 | `corpus/source-texts/ideologies/sen-development-as-freedom-1999.txt` | 154,119 | good | in copyright; full text; replaces the 51-page excerpt |
| Ecuador-Constitution.pdf | Constitution of Ecuador 2008 with amendments through 2015 (English, constituteproject.org) | 2008 | `corpus/source-texts/ideologies/ecuador-constitution-2008-amended-2015-en.txt` | 83,425 | good | English translation; includes the buen vivir / sumak kawsay and rights-of-nature articles |
| constitution-of-bolivia-spanish-constitucion-politica-del-estado_1801997239b3db3b3bbb5f94176a4d82.pdf | Constitución Política del Estado, Bolivia 2009 (Spanish, constituteproject.org) | 2009 | `corpus/source-texts/ideologies/bolivia-constitution-2009-es.txt` | 61,423 | good | Spanish original |
| citizenship-and-social-class-9780745304779-074530477x-9780745304762-0745304761_compress.pdf | T.H. Marshall, Citizenship and Social Class, with Tom Bottomore, Citizenship and Social Class: Forty Years On (Pluto 1992) | 1950 | `corpus/source-texts/ideologies/marshall-citizenship-and-social-class-1950-pluto-1992.txt` | 44,444 | good | in copyright; full essay plus Bottomore's later essay; replaces the 8-page excerpt |
| democratie_t2_2.pdf | Tocqueville, De la démocratie en Amérique II, troisième et quatrième parties (French, Chicoutimi e-text) | 1840 | `corpus/source-texts/ideologies/tocqueville-de-la-democratie-en-amerique-ii-parts-3-4-1840-fr.txt` | 66,555 | good | French; only parts 3 and 4 of volume 2 (the file says so); parts 1-2 of vol. 2 not supplied |
| 0712-01_Bk.pdf | Tocqueville, De la démocratie en Amérique, tome premier (12th ed., Pagnerre, 1848; French, scan) | 1835 | `corpus/source-texts/ideologies/tocqueville-de-la-democratie-en-amerique-tome-1-12th-ed-1848-fr.txt` | 95,285 | OCR | scanned; OCR with the English model (French accents and ligatures partly garbled, e.g. 'Democratie'); complete first volume through its table of contents |
| 2015.218162.The-Road.pdf | Hayek, The Road to Serfdom (University of Chicago Press, 1944, 8th impression 1945; full book, scan) | 1944 | `corpus/source-texts/ideologies/hayek-road-to-serfdom-1944.txt` | 85,716 | OCR | in copyright; scanned; OCR; full book through the index; replaces the condensed version |
| hf_l-xiii_enc_15051891_rerum-novarum_la.pdf | Leo XIII, Rerum Novarum (LATIN, Vatican web-page print) | 1891 | `corpus/source-texts/ideologies/leo-xiii-rerum-novarum-1891-la.txt` | 9,637 | OCR | scanned; OCR with the English model, so Latin diacritics/ligatures and some letters are garbled; includes web-page footer text |
| s13012-017-0605-9.pdf | Atkins et al., A guide to using the Theoretical Domains Framework of behaviour change to investigate implementation problems (Implementation Science) | 2017 | `corpus/source-texts/modern/atkins-et-al-theoretical-domains-framework-guide-implementation-science-2017.txt` | 13,868 | good | NOT the wanted paper: the 'Atkins et al. 2017' that item 11 needs is the ACT process reply to Ost, not this implementation-science methods paper |
| hf_p-xi_enc_19310515_quadragesimo-anno_it.pdf | Pius XI, Quadragesimo Anno (ITALIAN, Vatican web-page print) | 1931 | `(none)` | 0 | failed: PDF is blank | all 51 pages are empty (no text layer, no ink); looks like a failed print of the web page. Needs re-download. The German QA from the first pass is still the only QA text |
| creating-capabilities-the-human-development-approach-0674050541-9780674050549-0674061209-9780674061200_compress (1).pdf | Nussbaum, Creating Capabilities | 2011 | `(none)` | 0 | duplicate | byte-identical to the first-pass copy (already in the manifest); not processed again |

Totals: 99 files, 5,866,616 words. Good: 80. OCR: 11. Partial or other version: 6. Failed: 1. Duplicate: 1.

## Against corpus/audit/WANTED-SOURCES.md

### Section 1, the top 20

All 20 are present. Two are not the final published text:

- Item 3, Clark, Diener, Georgellis and Lucas (Economic Journal 2008): only the CEP working paper "Lags and Leads in Life Satisfaction" (DP 836, 2007) was supplied, not the journal article.
- Item 6, Chibanda et al. (JAMA 2016): the author manuscript, not the typeset paper.

Not supplied from the 'also cited' parts of items: Atkins et al. 2017 (the ACT reply to Ost, item 11). The file `s13012-017-0605-9.pdf` that Mars added is an Atkins et al. 2017 paper, but a different one (a Theoretical Domains Framework guide in Implementation Science), so it does not fill that gap. The Whitehall I rate ratio of 3.12 (item 18) is in the Marmot and Shipley BMJ 1996 paper that came in during the first pass (`modern/marmot-shipley-...-bmj-1996.txt`: 'had 3.12 times the mortality of the highest grade'), so that one is covered.

| # | Item | File |
|---|---|---|
| 1 | Killingsworth, Kahneman, Mellers, PNAS 2023 | killingsworth-kahneman-mellers-income-emotional-wellbeing-conflict-resolved-pnas-2023 |
| 2 | Kahneman and Deaton, PNAS 2010 | kahneman-deaton-high-income-evaluation-not-emotional-wellbeing-pnas-2010 |
| 3 | Clark et al. 2008 (working-paper version) | clark-diener-georgellis-lucas-lags-and-leads-life-satisfaction-cep-2007 |
| 4 | Chetty, Hendren, Katz, NBER w21156 | chetty-hendren-katz-effects-better-neighborhoods-children-mto-nber-w21156-2015 |
| 5 | Ludwig et al.: NBER w18772, Science 2012, NEJM 2011 | ludwig-et-al-long-term-neighborhood-effects-mto-nber-w18772-2012; ludwig-et-al-neighborhood-effects-long-term-wellbeing-low-income-adults-science-2012; ludwig-et-al-neighborhoods-obesity-diabetes-nejm-2011 |
| 6 | Chibanda et al. 2016 (author manuscript) | chibanda-friendship-bench-zimbabwe-rct-2016-manuscript |
| 7 | Williams et al., Cochrane CD007407 | williams-eccleston-cochrane-psychological-therapies-chronic-pain-2020 |
| 8 | Global Flourishing Study, Nature Mental Health 2025 | vanderweele-et-al-global-flourishing-study-profile-nature-mental-health-2025 |
| 9 | NICE NG222 (plus CG91, NG134, QS8, CG185, NG225 and others) | nice-ng222-depression-in-adults-treatment-2022 |
| 10 | Easterlin et al. PNAS 2012 and 2010, plus Knight's commentary | easterlin-et-al-china-life-satisfaction-1990-2010-pnas-2012; easterlin-et-al-happiness-income-paradox-revisited-pnas-2010; knight-economic-growth-and-the-human-lot-pnas-2012 |
| 11 | Hayes et al. 2006 (Atkins et al. 2017 ACT reply still missing) | hayes-et-al-acceptance-and-commitment-therapy-model-processes-outcomes-2006 |
| 12 | Frankl, Man's Search for Meaning | frankl-mans-search-for-meaning-1959 |
| 13 | Felitti et al. 1998 | felitti-et-al-ace-study-childhood-abuse-household-dysfunction-1998 |
| 14 | Temel et al. NEJM 2010 | temel-et-al-early-palliative-care-lung-cancer-nejm-2010 |
| 15 | Linehan et al. JAMA Psychiatry 2015 | linehan-et-al-dbt-high-suicide-risk-bpd-jama-psychiatry-2015 |
| 16 | Christakis and Fowler: NEJM obesity 2007, NEJM smoking 2008, and BMJ happiness 2008 (Fowler and Christakis) | christakis-fowler-spread-of-obesity-social-network-nejm-2007; christakis-fowler-collective-dynamics-of-smoking-nejm-2008; fowler-christakis-dynamic-spread-of-happiness-bmj-2008 |
| 17 | Porter and Haslam JAMA 2005; Charlson et al. Lancet 2019 | porter-haslam-refugee-mental-health-meta-analysis-jama-2005; charlson-et-al-who-prevalence-mental-disorders-conflict-settings-lancet-2019 |
| 18 | Marmot et al. Lancet 1997 and 1991; the Whitehall I rate ratio 3.12 is in Marmot and Shipley BMJ 1996 | marmot-et-al-job-control-coronary-heart-disease-whitehall-ii-lancet-1997; marmot-whitehall-ii-health-inequalities-british-civil-servants-1991; marmot-shipley-socioeconomic-differences-mortality-after-retirement-whitehall-bmj-1996 |
| 19 | Cuijpers et al. World Psychiatry 2023 | cuijpers-et-al-cbt-vs-control-conditions-409-trials-world-psychiatry-2023 |
| 20 | White et al. Sci Rep 2019 | white-et-al-120-minutes-a-week-in-nature-sci-rep-2019 |

### Section 5, primary texts for the ideology audits

Present now: Smith (Wealth of Nations, Theory of Moral Sentiments), Mill, Locke, Kant, Burke, Tocqueville (English vol. 1 Part I only; the full French tome 1 of 1848; vol. 2 parts 3 and 4 in French), Wollstonecraft, Marx (1844 Manuscripts, Capital vol. 1 in full, Gotha Programme), Kropotkin (both), Proudhon, Bakunin, Goldman, Gandhi, UDHR, both Covenants, Rerum Novarum (German and Latin), Quadragesimo Anno (German), the Arusha Declaration, the Ecuador 2008 constitution (English) and the Bolivia 2009 constitution (Spanish), and in the in-copyright list Hayek (full book), Friedman, Polanyi, Piketty, Deaton, Esping-Andersen, Marshall (full), Rawls, Berlin, Shklar (the one essay), Nisbet, MacIntyre, Beauvoir, Gilligan, Tronto, Kittay, Federici, Fanon, Illich, Scott, Ostrom, Sen (full), Nussbaum (Creating Capabilities), Dreze and Sen.

Still missing or partial:

- Quadragesimo Anno in Italian or Latin: the Italian Vatican print supplied is blank (51 empty pages), so it needs re-downloading. The German DAKS text from the first pass is the only QA text.
- Tocqueville: the English Liberty Fund PDF is itself an excerpt that stops at the end of Part I (419 pages; its last bookmark, 'End of the Volume, p. 276', is its last page), so English Part II is not here. The French tome 1 (1848) covers volume 1 completely. For volume 2 only parts 3 and 4 (French) came in; parts 1 and 2 of volume 2 are not supplied in either language.
- Hayek's 'The Intellectuals and Socialism' exists only in the condensed edition from the first pass; the full Road to Serfdom is now present.
- Nothing else from section 5 is known to be missing.

### Supplied but not on the list

NICE CG192, CG142, CG185, CG91, NG134, QS8, NG97, NG54, NG225; Marmot and Shipley BMJ 1996; Magni's review of Nussbaum (a secondary source, not the book); Fowler and Christakis BMJ 2008; Knight 2012; Charlson 2019; Caria and Dominguez 2016; Fuschi 2023; Atkins et al. 2017 (Theoretical Domains Framework guide); Tocqueville in French.

### Odd things

- `Unconfirmed 325007.crdownload` is a complete PDF of Deaton's *The Great Escape* (265 pages, through the index). It was still named .crdownload when the second pass ran.
- Marmot and Shipley (BMJ 1996) is a 4-page scan whose first page starts at the references; its two-column layout is interleaved in the OCR text.
- The Shklar PDF had a garbled text layer; the text here is a fresh OCR of the one essay (10 pages).
- The first-pass Tocqueville English file stops at the end of Part I chapter 8. The source PDF itself ends there (419 pages), so extraction was not cut.
- Fuschi's article was first filed as 2013. Its page footers say fasc. 2/2023 and the PDF was created in May 2023, so the slug and year were corrected to 2023.
- The Quadragesimo Anno Italian PDF is 51 blank pages (no text layer, no ink); OCR returns nothing.
- A second copy of Nussbaum's Creating Capabilities, named '... (1).pdf', is byte-identical to one already processed.
