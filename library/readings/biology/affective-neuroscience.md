# Affective neuroscience: five of Mars's neuroscience items, tested against sources

Written 2026-11-24 by a Claude subagent (Sonnet 5.5). This is a reading note, not a synthesis and not advice. Habits as in `../../README.md`.

## How to read the tags in this file

- **Every web source below was read through WebFetch, which returns a small model's summary of the page, not the page.** So I use `[opened via summariser]` where the README would say `[opened]`. Quotes tagged that way are what the summariser reported as verbatim. They are short and probably exact, but **reopen the source before citing a quote exactly.**
- `[recalled]` = from memory, not checked this session. `[inference]` = my reasoning.
- A fetch of PubMed and PMC began failing partway through the session with a CAPTCHA page. Several papers I wanted were therefore read only through a secondary page (press release, news article, review that cites them). Each such case is marked. The full list is under "What I could not open".
- Strength labels (strong / moderate / contested / discredited) are my judgement from the sources I could see. They are not a literature-wide verdict.

## What Mars said (from the project timeline, his own loose words)

"Amygdala mediating anxiety? Corpus callosum role, prefrontal cortex vs 'lizard brain', 5 mammalian emotional structures (the PLAY, EXPLORE, CARE, etc. thing)." He also asked about lust and desire, and about lonely people dying sooner; those are not covered here (see `loneliness-and-health.md` in this folder, which I did not read or edit).

Short scorecard before the detail (the plain version is under "Where the popular version is wrong"):

| Mars's item | Status |
|---|---|
| Amygdala mediates anxiety | Outdated and half-wrong. The amygdala is not "the fear centre", and for sustained anxiety the usual alternative (the BNST) is itself contested. |
| Corpus callosum role | Basically right as a topic. The textbook left-brain/right-brain story that sits next to it is wrong. |
| PFC vs lizard brain | The "lizard brain" half is rejected by comparative neuroscientists. PFC-limbic regulation survives in a weaker, messier form. |
| 5 mammalian emotional structures, "PLAY, EXPLORE, CARE" | Number and one name are wrong. Panksepp lists **seven**, and the "EXPLORE" one is called **SEEKING**. |

---

## 1. The amygdala: fear, anxiety, threat

**Mars's claim as he stated it:** the amygdala mediates anxiety (he put a question mark on it himself).

### What the sources say

**The classic story and its revision.** Fear lives in the amygdala, which drives freezing, heart rate and stress hormones. The revision, from LeDoux, splits this in two.

- LeDoux 2012, "Rethinking the Emotional Brain" (Neuron). `[opened via summariser]` He proposes "survival circuits" (defence, energy and nutrition, fluid balance, thermoregulation, reproduction) as the thing the amygdala belongs to, not "emotion circuits". The amygdala "plays a key role in defense conditioning", but "Survival circuits are not posited to have any direct relation (causal role) in feelings." Conscious feelings arise when a global organismic state is represented in a cortical "cognitive workspace" and labelled. He also writes there is "no anger/aggression circuit in the present scheme." URL: https://www.cns.nyu.edu/labs/Ledouxlab/pdf/rethinkingEM.pdf
- LeDoux & Pine 2016, "Using Neuroscience to Help Understand Fear and Anxiety: A Two-System Framework" (Am J Psychiatry). `[opened via summariser]` Defensive circuits (mostly subcortical, largely nonconscious) run behaviour and physiology. Separate cortical circuits generate the conscious feeling. "the amygdala is not itself responsible for the experience of fear"; "there is no fear or anxiety locus to target"; "a conceptual reframing is needed". Summariser reports that the BNST is placed in the defensive system too: engaged by uncertain threat, supporting behavioural inhibition and risk assessment, contributing to anxiety "indirectly, as the amygdala does to fear". URL: https://ajp.psychiatryonline.org/doi/full/10.1176/appi.ajp.2016.16030353
- The critique from the other side. Fanselow & Pennington 2017, "A Return to the Psychiatric Dark Ages with a Two-System Framework for Fear" `[opened via summariser]` (PMC5794606). They reject the orthogonality of behaviour and subjective fear and argue for a single "central fear generator"; they cite SM and say the amygdala is a major contributor to a broader fear network. They quote LeDoux & Pine as holding that "the terms fear and anxiety should only be used in reference to subjective mental experience". URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5794606. (I saw the existence of a second reply, "The Danger of LeDoux and Pine's Two-System Framework for Fear", in search results only. Not opened.)

**Barrett's constructed-emotion critique.**
- Barrett 2017, "The theory of constructed emotion" (SCAN). `[opened via summariser]` "emotion categories don't have distinct, dedicated neural essences." On the amygdala: "information from the amygdala to the cortex is not 'emotional' per se, but signals uncertainty." She cites amygdala-damage patients whose emotional abilities vary as evidence against a fixed fear circuit. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5390700
- Lindquist et al. 2012, meta-analysis of emotion imaging (BBS). `[opened via summariser]` Abstract: "we found little evidence that discrete emotion categories can be consistently and specifically localized". On the amygdala: voxels were more consistently active in fear perception than in other categories, but were not selective for fear, and fear experience did not give consistent amygdala increases; "Our meta-analytic findings were inconsistent with a locationist hypothesis of amygdala function." The authors' own limits: they made "analysis choices that favored a clear and unbiased test of the locationist approach", and imaging resolution is poor for small subcortical structures. URL: https://canlab.yale.edu/sites/default/files/lindquist_2012_meta.pdf
- Adolphs 2017 sits between them. `[opened via summariser]` He calls the question of whether fear is "in the amygdala" nonsensical (the amygdala is one necessary part of a distributed system). He agrees with LeDoux that "fear" can smuggle in conscious experience but rejects LeDoux's remedy of dropping the word; he would define emotion states functionally, without reference to consciousness. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5390692

**Human lesion cases.** Urbach-Wiethe disease is a rare genetic condition that calcifies the amygdalae, sometimes almost selectively `[recalled]`. Patient SM is the best-studied case.
- Feinstein et al. 2011 (Curr Biol), SM. `[opened via summariser]` At an exotic pet store she "held the snake for over three minutes" and tried to touch a tarantula; in a haunted house she led strangers through and rated her fear 0; across 10 fear-inducing film clips she showed no fear responses. Her other emotions looked normal. Authors: "the human amygdala plays a pivotal role in triggering a state of fear." One patient, mostly observational and self-report, no physiology in the field tests. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3030206
- Feinstein et al. 2013 (Nat Neurosci), three Urbach-Wiethe women (SM and the twin sisters AM and BG), single breath of 35% CO2. `[opened via summariser]` All three panicked, including on the first trial; only 3 of 12 healthy comparison women did. Authors: "the amygdala is not required for fear and panic"; "an intact amygdala may normally inhibit panic". Anticipatory skin conductance and heart-rate rise before inhalation was reduced. Limits: three patients, all female, incomplete physiology, one CO2 dose, speculative mechanism, and the age at which the lesions arose is unclear (so developmental compensation is possible). URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3739474
- Khalsa et al. 2016 (J Neurosci), the twins, isoproterenol infusion (a drug that causes palpitations and breathlessness). `[opened via summariser]` BG had a full panic attack, AM did not and reported no breathlessness at any dose. Authors: "the amygdala is not strictly required for the experience of panic anxiety" and "damage to the amygdala can diminish cardiorespiratory interoception". N = 2. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC4804013

**What "mediating anxiety" means: BNST vs amygdala.** The popular model: the central amygdala (CeA) handles brief, clear threat ("fear"), the bed nucleus of the stria terminalis (BNST) handles sustained, uncertain threat ("anxiety"). I did not open the originating papers (Davis and colleagues, `[recalled]`, rodent startle work). I opened a review that tests that split:
- Fox & Shackman 2017 (Neurosci Lett). `[opened via summariser]` The two regions "are more alike than different"; evidence for a clean fear/anxiety dissociation is mixed; "Absent that, claims of anatomical dissociation are unwarranted." They use the undifferentiated phrase "fear and anxiety" to avoid the problem. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5976525

### Strength of evidence

- "The amygdala is the fear centre": **discredited** as stated (SM's CO2 panic; Lindquist's lack of selectivity; even SM's own authors only claim a trigger role for external threat).
- "The amygdala is important for detecting and responding to threat and salience, and for defence conditioning": **strong** (rodent work, LeDoux 2012; human lesion cases).
- "The amygdala generates the *feeling* of fear": **contested**. LeDoux says no; Fanselow says the behavioural/subjective split is unjustified; Feinstein 2011 says the amygdala triggers the state; Barrett says the question is malformed.
- "BNST = anxiety, amygdala = fear": **contested** to weak in its strict form.

### Limits

Small-n lesion cases of unknown lesion timing; fMRI cannot resolve the BNST well `[inference, from the Lindquist caveat about small structures]`; I read all of these only through summaries; I did not open the animal papers underneath.

### How this bears on the notebook's flourishing question `[inference]`
- If fear-the-feeling and fear-the-defence-response come apart, which one does a flourishing practice target, and can a person tell from inside?
- SM is fearless toward snakes and haunted houses and panics under air hunger. Is "fearlessness" a single thing, or are there several, and which would a tradition's claims about equanimity be about?
- If anxiety is a cortical story built on top of nonconscious defence, does a practice that changes the story (reappraisal, meditation) change the defence circuit at all? (See Buhle and Kral below.)

---

## 2. Corpus callosum and split-brain

**Mars's claim:** a corpus callosum "role" (he does not say which). He is interested in the Buddhist "self as post-hoc narration" idea, which is why the interpreter claim matters.

### What Sperry and Gazzaniga showed

- Sperry's Nobel lecture 1981. `[opened via summariser]` The summariser reports he did not use phrases like "two conscious systems". He wrote: "Each disconnected hemisphere behaved as if it were not conscious of cognitive events in the partner hemisphere." He reports the minor hemisphere as superior at some spatial, nonverbal, holistic tasks, and that by the mid-1970s the view was "the mute hemisphere may be conscious at some lower elemental levels". URL: https://www.nobelprize.org/prizes/medicine/1981/sperry/25059-roger-w-sperry-nobel-lecture-1981/
- Gazzaniga 2005, "Forty-five years of split-brain research and still going strong" (Nat Rev Neurosci). `[opened via summariser]` Language is mostly left hemisphere; right is better at visuospatial processing. "In humans, a severed callosum precludes all such visual communication, even though the anterior commissure remains intact" (unlike monkeys). Posterior callosum carries sensory transfer, anterior carries attentional and higher transfer. URL: https://people.psych.ucsb.edu/gazzaniga/michael/PDF/Forty-five years of split-brain research and still going strong.pdf
- Gazzaniga 2000, Brain, "does the corpus callosum enable the human condition?" `[opened via summariser, first 100k characters only]` He proposes the callosum allowed specialised systems to develop, and the summariser notes the evolutionary account is "largely speculative" and the data come from "a small number of heavily studied patients". URL: https://scispace.com/pdf/cerebral-specialization-and-interhemispheric-communication-n4tbsxi8bf.pdf

### What the left-brain/right-brain popular story gets wrong

- Nielsen et al. 2013 (PLoS ONE), resting-state fMRI in 1,011 people aged 7 to 29. `[opened via summariser]` Nine left-lateralised hubs (including language regions) and eleven right-lateralised hubs (including attention-control regions) exist, but lateralisation "appears to be a local rather than global property of brain networks". People are not "left-brained" or "right-brained" as a whole; specific functions such as language are lateralised. Limits: connectivity strength only, no behavioural or handedness data. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3743825
- The Wikipedia page on the interpreter, as read through the summariser, says Gazzaniga himself later called a simple right/left model "a gross oversimplification". That is a weak source; `[recalled]` that Gazzaniga has said similar things in popular writing, unchecked.

### Callosotomy outcomes

Callosotomy is a treatment for severe epilepsy, so patients are not a random sample of people.
- Chan et al. 2018 meta-analysis (J Neurosurg). `[opened via summariser]` 58 studies, 1,742 patients; about 18.8% completely seizure-free and 55.3% drop-attack-free; perioperative adverse events 8.1 to 12.4%; "The most common complications included transient lower-extremity weakness, transient aphasia or mutism, and infection." Disconnection syndrome 12.4% after partial, 8.0% after complete callosotomy (difference not significant). Neurocognitive outcomes were not analysed. Nearly all studies retrospective, uncontrolled. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC6274594
- A 2023 long-term meta-analysis (Epilepsia/Brain Behav, search result 36929636). `[opened via summariser]` 49 case series, 1,644 patients, follow-up at least a year: complete seizure freedom 12.38%, drop-attack freedom 61.86%; complete callosotomy beat anterior for drop attacks (71.5% vs 57.1%) but not for overall seizure freedom. GRADE low to moderate. It does not report complications. URL: https://pubmed.ncbi.nlm.nih.gov/36929636/
- Note the two meta-analyses disagree on overall seizure freedom (18.8% vs 12.4%); the follow-up thresholds differ. I did not reconcile them.

### Unity of the self: what is open

- Pinto et al. 2017 (Brain), two patients with complete callosotomy. `[opened via summariser, abstract-level]` Stimuli could not be compared across half-fields, so "each hemisphere processes information independently of the other", yet patients showed awareness and above-chance recognition across the whole visual field with either hand or voice. Conclusion: callosotomy "does not create two independent conscious perceivers". URL: https://pubmed.ncbi.nlm.nih.gov/28122878/
- Volz & Gazzaniga (2018 reply, as hosted at labs.psych.ucsb.edu). `[opened via summariser]` They reply that the right hemisphere "includes a stream of consciousness that is separate from that of the left hemisphere", and that Pinto's results may reflect cross-cueing, ipsilateral hand control or subcortical transfer; unified control "only seems warranted if a number of alternative explanations has been ruled out". They note Pinto did not report reaction times. URL: https://labs.psych.ucsb.edu/miller/michael/PDF/volz_gazzaniga_2018.pdf
- de Haan, Corballis, Hillyard, Marzi, Seth, Lamme, Volz, Fabri, Schechter, Bayne, Corballis, Pinto 2020 (Neuropsychol Rev), a joint review by people on both sides. `[opened via summariser]` "Perception appears to be more split, while responding remains largely unified." "The current consensus is that the body of evidence is insufficient to answer this question" (one vs two consciousnesses). Patients are socially ordinary and report feeling unchanged. Individual differences are large. The review says the classic picture has "eroded". Its main body does not discuss the interpreter. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7305066
- Schechter's book (reviewed by Godfrey-Smith, NDPR). `[opened via summariser]` She argues for "two experiencing subjects" in at least some cases while a patient remains one person. Reviewer is "convinced that sometimes there are probably two minds there", not always, and thinks switching between one and two is underexplored. URL: https://ndpr.nd.edu/reviews/self-consciousness-and-split-brains-the-minds-i/

### The interpreter claim: status

- Claim: a left-hemisphere module that "creates a schema or 'story' about events that goes beyond the actual available information" (Gazzaniga 2005, `[opened via summariser]`, same URL as above). He draws a consequence for the self: "a sense of self arises out of distributed networks in both hemispheres", with the interpreter building the narrative from that input (summariser's wording of his conclusion; the quoted fragment is from the same page).
- Founding demonstration: patient P.S., chicken claw shown to the left hemisphere and a snowscape to the right; he picks a chicken and a snow shovel and the left hemisphere explains "The chicken claw goes with the chicken, and you need a shovel to clean out the chicken shed." `[opened via summariser]` of a Scientific American excerpt (a popular source): https://www.scientificamerican.com/article/true-stories-of-trauma-and-madness-and-why-portrait-sitters-tend-to-face-left-excerpt/ . The experiment is from Gazzaniga & LeDoux 1978 `[recalled]`; it did not appear in the Gazzaniga 2005 text I read.
- Where it stands `[inference, from what I saw]`: (a) it is a claim about specific patients (one famous demonstration, few patients), not a replicated meta-analytic result I could find; (b) the 2020 joint review does not discuss it, and says the underlying one-vs-two question is undecided; (c) the extension to everyone's everyday self-narration rests on Gazzaniga's own later work (per the Wikipedia summary) and on a different literature, Nisbett and Wilson 1977 on confabulated reasons in intact people `[recalled, unchecked]`. I did not find a direct test of the "left hemisphere only" localisation in intact brains. Strength: **interpreter as left-hemisphere module: contested to weak; people confabulating reasons for their actions: moderate, `[recalled]`.**

### Strength of evidence

- Callosal disconnection impairs interhemispheric transfer of perception and attention: **strong**.
- "Two separate streams of consciousness": **contested** (Sperry-Gazzaniga-Volz-Schechter vs Pinto and others).
- "Left brain logical / right brain creative as personality types": **discredited** (Nielsen).
- Interpreter as a localised module and as explanation of the self: **contested to weak**.

### Limits

Patients had severe epilepsy since childhood, often with other lesions and extensive learned compensation; sample sizes of one to a handful; what a hemisphere "experiences" is inferred from behaviour; I read most items through summaries.

### How this bears on the notebook's flourishing question `[inference]`
- If patients with a severed callosum are socially ordinary and "report feeling unchanged", what does the felt unity of the self depend on? Is it a property of the brain or of the report?
- The strongest versions of the interpreter story and the Buddhist non-self story sound alike, but the interpreter claim names a mechanism (a left-hemisphere module) that Buddhist texts do not. Is the resemblance doing any work, or is it only a metaphor?
- Both camps in the split-brain dispute agree that "one vs two subjects" is undecided. Does a flourishing question that presumes a unit of flourishing (an individual) lean on a premise this literature has not settled?
- Patient R (see §5) kept normal self-awareness with most of the insula, ACC and mPFC gone. Taken with split-brain data, does anything in this literature localise the self at all?

---

## 3. "Prefrontal cortex vs lizard brain"

**Mars's claim:** a prefrontal "enlightened" or rational brain versus a "lizard brain" (he later linked this to lust and enlightenment).

### Triune brain and why it is rejected

MacLean's triune brain: reptilian complex (basal ganglia), paleomammalian (limbic system), neomammalian (neocortex), each added on top of the last and each with its own mentality `[recalled]`. I did not open MacLean.

- Cesario, Johnson & Eisthen 2020, "Your Brain Is Not an Onion With a Tiny Reptile Inside" (Current Directions in Psychological Science). Abstract only, through two summaries. `[opened via summariser]` It calls the idea of newer structures layered over older ones, producing newer abilities, a misconception that "has long been discredited among neurobiologists"; it notes "the clear and unanimous agreement on these issues among those studying nervous-system evolution"; and ends "We urge psychologists to abandon this mistaken view of human brains." Salon's report: of 20 introductory psychology textbooks (2009 to 2017), 14 discussed brain evolution and 86% of those contained at least one inaccuracy of this kind; only two matched the comparative consensus. Authors suggest the idea persists because it fits everyday experience of being overwhelmed by emotion. URLs: https://www.psychologicalscience.org/journals/current-directions/0963721420917687/ ; https://www.salon.com/2020/05/17/no-you-dont-have-a-lizard-brain-why-the-psychology-101-model-of-the-brain-is-all-wrong . SAGE full text failed; I did not read the paper's argument or evidence.
- Font 2025 (The Ecological Citizen essay, not a primary paper). `[opened via summariser]` "The three layers implied by the triune brain were already present in the common ancestor of all living vertebrates." Reptiles have the same major subdivisions as mammals. URL: https://roderic.uv.es/bitstreams/8574f378-af7f-4566-bd36-db0275b8bb12/download
- I saw one 2026 item (a Discovery Institute blog headlining a "McGill University refutes pop psychology claim..."), but the page redirect loop prevented reading it, so I do not know whether it reports a new paper.

### What is better supported: prefrontal-limbic regulation

- Buhle et al. 2014, meta-analysis of cognitive reappraisal imaging (Cerebral Cortex). `[opened via summariser]` 48 studies. Reappraisal "activated cognitive control regions and lateral temporal cortex, but not vmPFC", and "modulated the bilateral amygdala, but no other brain regions." The authors read this as altered semantic representations reducing amygdala response, not control regions acting on the amygdala via vmPFC. URL: https://pubmed.ncbi.nlm.nih.gov/23765157/
- Braunstein, Gross & Ochsner 2017 (SCAN). `[opened via summariser]` Explicit regulation (e.g. reappraisal) uses dlPFC, vlPFC, dACC, dmPFC; implicit regulation (extinction) leans on vmPFC. But "we do not know whether one or both dimensions underlie the difference in PFC recruitment"; most neural evidence is correlational; the vmPFC's roles are debated; some old vmPFC lesion findings may reflect damage to fibres of passage. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC5647798
- Etkin, Büchel & Gross 2015 (Nat Rev Neurosci): abstract only; proposes one framework using value-based decision and reinforcement-learning ideas. `[opened via summariser]` URL: https://www.nature.com/articles/nrn4044
- Pessoa 2010, "Emergent processes in cognitive-emotional interactions" (Dialogues Clin Neurosci). `[opened via summariser]` The amygdala has "massive interconnection with cortex"; prefrontal regions connect "vertically" to brainstem and limbic structures; "it may be simply counterproductive to attempt to separate emotion and cognition." URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3117594

### Contested

Whether control is truly top-down from PFC onto amygdala (causal) or the two are one network (Pessoa); whether vmPFC is the "brake" (Buhle found it not recruited in reappraisal); and the developmental claim that adolescent behaviour reflects an immature "brake" on a strong "accelerator" (I saw nothing on this and did not open it; `[recalled]` only).

### Strength of evidence

- Triune brain as evolutionary theory: **discredited** among the comparative neuroscientists whose statement I could see.
- Prefrontal regions reduce amygdala activation under instructed regulation: **moderate** (many imaging studies, mostly correlational).
- "Cortex = rational, subcortex = emotional, in conflict": **contested** to weak; the vertical-integration view is the live alternative.

### Limits

Imaging meta-analyses of instructed reappraisal in lab samples; the Cesario paper's full argument unread; the "limbic system" as a unit is itself criticised `[recalled]`, not checked here.

### How this bears on the notebook's flourishing question `[inference]`
- If there is no "reptile" under the "mammal", then "lust as a lower animal drive against a higher self" loses its anatomical basis. What does a tradition's framing of desire look like without it?
- If regulation works by changing how a stimulus is represented (Buhle's reading), is that closer to changing a story than suppressing a drive, and which does a flourishing practice want?
- The lizard-brain model persists because it matches felt experience (Cesario via Salon). Does the notebook's own talk of "base" and "higher" states inherit that?

---

## 4. Panksepp's primary emotional systems

**Mars's claim:** five mammalian emotional structures, including PLAY, EXPLORE, CARE.

### The list as Panksepp writes it

- Panksepp 2011, "Cross-Species Affective Neuroscience Decoding of the Primal Affective Experiences of Humans and Related Animals" (PLoS ONE 6(9):e21236). `[opened via summariser]` "they are SEEKING, RAGE, FEAR, LUST, CARE, PANIC/GRIEF and PLAY." Seven. No additional primary system in that paper. Sensory affects (pleasures and displeasures of sensation) and homeostatic affects (hunger, thirst, pain) are treated as separate from the seven. Capitals mark brain-system labels, not everyday words. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3168430 (a PMC fetch of this ID returned the PLoS paper, though my search had labelled it differently; the summariser read characters 0 to 100,000 of ~107,000).
- Panksepp 2007, Perspectives on Psychological Science. `[opened via summariser]` Seven "prototype" systems named SEEKING, RAGE, FEAR, LUST, CARE, PANIC, PLAY. URL: https://sanlab.psych.ucla.edu/wp-content/uploads/sites/31/2016/03/Panksepp_2007_Perspectives.pdf
- Davis & Montag 2019 (Front Neurosci), a review by Panksepp's associates. `[opened via summariser]` "carved out seven primary emotional systems"; positive SEEKING, CARE, PLAY, LUST; negative FEAR, SADNESS, ANGER in the abstract, with RAGE/Anger and PANIC/Sadness in the body, so labels vary. The number of distinct primary affects is "unsettled". Not an independent critique. URL: https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2018.01025/pdf (I read this through PMC6344464).
- `[recalled]`: SEEKING was earlier called EXPECTANCY; the early list had four (SEEKING/expectancy, RAGE, FEAR, PANIC) and LUST, CARE, PLAY were added; the book "The Archaeology of Mind" (Panksepp & Biven 2012) gives the seven. I did not open the book.

**On Mars's version.** "5" is not Panksepp's number. "EXPLORE" is not a Panksepp label; SEEKING is the closest match. The summariser reported no "later additions" beyond seven in the sources I read. I did not find where "5" comes from; `[inference]` it may be conflated with other lists (Ekman's six basic emotions, the Big Five personality traits) or just remembered loosely. LUST and PANIC/GRIEF are the ones that connect to his later questions about desire and loneliness.

### Evidence

- Subcortical stimulation: Panksepp 2011 `[opened via summariser]` says localised electrical stimulation of subcortical sites evokes unconditioned emotional behaviours and can serve as reward or punishment; "the neocortex is not essential for the generation of primary-process emotionality"; decorticate juvenile rats play almost normally (Panksepp 2007, same page); stimulating human periaqueductal gray gives intense feelings. He describes the primary-process level as "experience without knowing, but intensely experienced nonetheless."
- Play and tickling. `[opened via summariser]` Bering, Scientific American (adapted from a 2012 book): Panksepp argues juvenile rats "laugh", with 50-kHz ultrasonic chirps in "heterospecific hand play" (tickling); tickled rats sought the hand; most ticklish rats were most playful. Panksepp: "We have tried to negate our view over and over, and have failed to do so." He concedes the data do not show a sense of humour. URL: https://www.scientificamerican.com/article/rats-laugh-but-not-like-human/ . The primary paper (Panksepp & Burgdorf 2003, Physiol Behav; `[recalled]`) I could not open.
- Ishiyama & Brecht 2016 (Science), via a Nature news item. `[opened via summariser]` Five rats; trunk somatosensory cortex neurons fired most to belly tickling; stimulating them evoked chirps; chirping fell on a bright, elevated platform ("fear suppresses activity in the somatosensory cortex"); activity was also seen during play chases without touch. Caveats in the piece: chirps as enjoyment is an interpretation; Panksepp suggests testing whether rats seek the stimulation. URL: https://www.nature.com/articles/nature.2016.20973
- Separation distress (PANIC/GRIEF). I did not open a primary source. `[recalled]` Panksepp's opioid account of separation calls and social bonding. Adjacent, `[opened via summariser]`: Woo et al. 2014 (Nat Commun), N = 60 and 91, found that physical pain and social rejection had separable multivariate fMRI patterns even where gross activation overlaps: "Rather than co-opting pain circuitry, rejection involves distinct affective representations in humans." This is a human imaging result and does not test the rodent systems, but it cuts against a common shortcut that social pain is physical pain. URL: https://www.nature.com/ncomms/2014/141117/ncomms6380/full/ncomms6380.html

### Critiques

- LeDoux 2012 (`[opened via summariser]`) disputes inferring feelings in other animals from behaviour: "But it's hard to justify anthropomorphic speculation in science." He argues basic-emotion circuits have weak evidence, with survival circuits as the alternative (see §1).
- Barrett 2017 (`[opened via summariser]`) classes basic emotion theories under the "classical view", yet the summariser says the article does not mention Panksepp by name, so I cannot say what she says about his specific work. Treat any claim that "Barrett criticised Panksepp in this paper" as unverified.
- Adolphs 2017 (`[opened via summariser]`) calls Panksepp a "basic emotion" theorist in the evolutionary sense who proposed a different set from other theorists, and wants emotion defined as functional states not requiring experience.
- Panksepp's replies (2007): constructivism rests mainly on correlational human data; fMRI is biased to fast cognitive processes; "Constructivism and a reasonably complex basic emotion theory can easily coexist"; the systems are "largely objectless tools for living" at first and are attached to objects by learning. `[opened via summariser]`
- Davis & Montag 2019 itself notes that animal feelings cannot be measured directly and that "the primary-process emotions require no learning" is disputed by constructivists.

### Strength of evidence

- Subcortical circuits that organise species-typical behaviour (defence, play, separation calls, seeking) and are conserved across mammals: **moderate to strong** (decades of stimulation and lesion work in animals).
- That there are exactly seven and that they are the "primary" categories: **contested**; the authors in his own camp say the number is unsettled, and Adolphs notes other basic-emotion theorists propose other sets.
- That these systems generate felt affect in animals ("affective consciousness"): **contested**; this is the point of disagreement with LeDoux and, in a different way, Barrett and Adolphs. Evidence for feeling is inferential (preference and avoidance, reward from stimulation).
- Rat "laughter" as joy: **moderate for play-related positive state, contested for "laughter"/"joy" language**; the summarised sources say chirps and cortical activity do not alone show enjoyment.

### Limits

Mostly rodents and some cats and primates; intense stimulation experiments and the interpretation of "reward" are inferential; Panksepp is both the main generator and main interpreter of the data; I could not open his primary play and separation papers or the book.

### How this bears on the notebook's flourishing question `[inference]`
- SEEKING is described as an objectless drive that learning attaches to objects. How does that map onto Buddhist craving and clinging, and does it separate "wanting" from "liking" `[recalled: Berridge, not opened]`?
- LUST, CARE, PLAY and PANIC/GRIEF are all social. If these are conserved systems, what do they imply about what a flourishing life needs, and does any of them have a "flourishing" counterpart in Buddhist accounts?
- If animal affect is real but unmeasurable, how should the notebook treat its own claims about the feelings of other minds, including AI?

---

## 5. Adjacent: interoception, polyvagal, oxytocin, contemplative neuroscience

### 5a. Interoception and the insula

**Claim in the popular version:** the insula is where the body is felt and where the self is; interoception grounds emotion.

- Khalsa et al. 2018, "Interoception and Mental Health: A Roadmap" (supplement). `[opened via summariser]` Terminological mess: "interoceptive awareness" has been used loosely; separate **accuracy** (objective tracking, e.g. heartbeat detection), **sensibility** (self-rated tendency to notice), and **insight** (match between accuracy and confidence). "Interoceptive accuracy necessarily depends upon interoceptive attention", and the original term was an eating-disorder subscale where "only 2 of the 10 items actually assessed interoception-related symptoms". URL: https://escholarship.org/content/qt23r2r3t3/qt23r2r3t3.pdf
- Philippi et al. 2012 (PLoS ONE), Patient R. `[opened via summariser, through a ScienceDaily press page]` Extensive bilateral damage to insula, ACC and mPFC (about 10% of insula and 1% of ACC remaining, and abnormal), plus temporal damage and severe amnesia. He passed standard tests of self-awareness: mirror and photo recognition, introspection, sense of agency. Said: "I am just a normal person with a bad memory." Authors argue self-awareness is not localised in these regions. A 2009 study showed he could still sense his own heartbeat. URL: https://sciencedaily.com/releases/2012/08/120822181228.htm
- Amygdala-lesion twins above (§1) show interoception-linked panic without an amygdala. Not insula work, but relevant to where body signals are processed.
- Craig's insula papers and Seth's interoceptive inference were not opened.

**Strength:** insula and interoception are involved in emotion and awareness of body states: **moderate** `[inference from these partial reads]`; insula as seat of the self: **contested to discredited** (Patient R, one patient with unusual lesions); interoceptive accuracy tasks as clean measures: **contested** (attention confound, mixed metrics, Khalsa).

**Limits:** n = 1 for Patient R; his lesions are disconnected rather than absent; I did not open Craig, Critchley, Garfinkel or Barrett and Simmons.

### 5b. Vagal and polyvagal claims

**Popular version (Porges):** a "ventral vagus" evolved in mammals for social engagement and safety, a "dorsal vagus" mediates shutdown; heart-rate variability reads this state `[recalled]`.

- The critical side: a 2023 Biological Psychology review (vol. 180, art. 108569) `[opened via summariser]`, whose authors the page did not show, says the theory leans on a "social vs asocial" dichotomy between mammals and reptiles that is "overly simplistic", and that "PT has misused the terms 'social' and 'asocial'." URL: https://pubmed.ncbi.nlm.nih.gov/37094735/
- A news report (MJA InSight+, 9 March 2026) on a paper described as "Why the Polyvagal Theory is Untenable", led by Paul Grossman with 38 co-authors, in Clinical Neuropsychiatry `[opened via summariser]`. It says the paper rejects five key premises: the dorsal vagus does not cause large heart-rate slowing in freezing; respiratory heart-rate variability is overinterpreted; freezing and dissociation are not mainly dorsal-vagal; evidence does not support a mammalian repurposing of the ventral vagus for social functions. "There is absolutely no evidence to support this role of the dorsal vagus, and much to speak against the theory." It adds "dismissing somatic therapies, or psychotherapy, is not the point". It reported no reply from Porges. URL: https://insightplus.mja.com.au/2026/9/polyvagal-theory-debunked-in-comprehensive-new-study
- Grossman's own 2023 Biol Psychol paper, "Fundamental challenges and likely refutations of the five basic premises of the polyvagal theory": title and a one-line abstract only (Zenodo). Porges's replies were not opened.

**Strength:** the specific evolutionary and physiological premises: **contested, with the detailed critique strongly against**; clinical usefulness of "co-regulation"/"safety" ideas is a separate question I did not test.

**Limits:** all critic-side material was read through news or abstract-level pages; Porges's side not seen; the 2026 paper is not itself opened.

### 5c. Oxytocin

**Popular version:** oxytocin is the trust, bonding and love hormone.

- Nave, Camerer & McCullough 2015 (Perspect Psychol Sci). `[opened via summariser, abstract only]` Cumulative evidence does not robustly show that human trust is reliably associated with oxytocin or caused by it. "the simplest promising finding associating intranasal OT with higher trust has not replicated well". Plasma oxytocin measures are flawed; genetic findings inconsistent. URL: https://pubmed.ncbi.nlm.nih.gov/26581735/
- Walum, Waldman & Young (statistical and methodological considerations for intranasal oxytocin studies). `[opened via summariser]` Low prior odds, partly because little oxytocin reaches deep brain via the nose; human intranasal effect sizes averaged d = 0.28 in healthy subjects and d = 0.32 in clinical trials, against d = 0.76 in vole studies with central manipulation. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC4690817
- Leng & Ludwig 2016, "Intranasal Oxytocin: Myths and Delusions". Not opened; the only text I have is one line, via a McCullough blog quoting its abstract: "The wish to believe in the effectiveness of intranasal oxytocin appears to be widespread". URL: https://michael-mccullough.com/social-science-evolving/blog/2015/05/20/human-oxytocin-research-gets-a-drubbing (blog dated May 2015 though the paper is 2016 `[recalled]`; I could not square those dates.)
- Berendzen et al. 2023 (Neuron), prairie voles. `[opened via summariser, abstract only]` Three CRISPR lines lacking the oxytocin receptor still formed partner preferences, and mutant mothers delivered viable pups and raised them to weaning. Authors conclude attachment, parturition and parental care can occur without oxytocin receptor signalling. Caveat the summariser flagged as its own inference: knockouts can allow developmental compensation, unlike acute drug blockade. URL: https://pubmed.ncbi.nlm.nih.gov/36708707/

**Strength:** oxytocin in birth and lactation is **strong** `[recalled]`; "oxytocin raises trust in humans via nasal spray": **contested leaning discredited** (non-replication, penetration doubts); "oxytocin is necessary for pair bonding in voles": **weakened** by the knockouts, not dead.

**Limits:** abstract-level reads; animal results cannot be transferred to humans; I did not open meta-analyses of oxytocin and cooperation or the autism trials `[recalled only]`.

### 5d. Is there a measurable signature of "enlightened" states?

Short answer from what I could open: I found no study that measures "enlightenment" or awakening as such, nor a validated signature. What exists are group comparisons of meditators vs others and a few single-case studies of concentration states.

- Brewer et al. 2011 (PNAS), experienced meditators vs matched novices practising three meditation types. `[opened via summariser]` Core default-mode regions (medial PFC and posterior cingulate) were "relatively deactivated in experienced meditators across all meditation types", with stronger coupling between posterior cingulate, dorsal ACC and dlPFC. Authors: "consistent with decreased mind-wandering." Cross-sectional comparison; cannot show meditation caused it. URL: https://ora.ox.ac.uk/objects/uuid:3fb4eb7e-ccd2-4e89-a9ee-7b050e191898
- Lutz et al. 2004 (PNAS). `[opened via summariser, abstract only]` Long-term Buddhist practitioners "self-induce sustained electroencephalographic high-amplitude gamma-band oscillations" during meditation; baseline gamma-to-slow ratio was already higher than in controls. Sample size not shown on the page I got; `[recalled]` it was small (about eight practitioners). URL: https://www.win.ox.ac.uk/publication/387629
- Chowdhury et al. 2024 (NeuroImage), jhana. `[opened via summariser]` One 52-year-old teacher, 20,000+ hours, 27 fMRI and 29 EEG runs. Reduced within-network modularity and broadband EEG power decreases; bliss ratings correlated with some measures. But n = 1; self-report given by the meditator who helped define the items; the authors "did not perform any formal statistical test to establish differences between control and ACAM-J ratings"; fMRI results depended on which control task was used; many correlations uncorrected. Jhana here means a concentration-absorption state, not awakening. URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC11770875/
- Kral et al. 2022 (Science Advances), two RCTs pooled, over 200 meditation-naive adults, MBSR vs active control vs none. `[opened via summariser, through ScienceDaily]` "No significant differences in structural brain changes" between MBSR and either control; both MBSR and the active control raised self-reported mindfulness. This is a non-replication of earlier structural-change findings. Authors' caveats: healthy sample, only eight weeks, mixed practices; self-selected enrolment may matter. The page did not mention the amygdala. URL: https://sciencedaily.com/releases/2022/05/220520144651.htm
- Van Dam et al. 2018 "Mind the Hype" (Perspect Psychol Sci), via the APS press release. `[opened via summariser]` "Mindfulness" lacks a single definition; many studies use inactive controls; imaging may be confounded by head motion and breathing; "Contemplative neuroscience has often led to overly simplistic interpretations". Britton: "We are sometimes overselling the benefits of mindfulness." URL: https://www.psychologicalscience.org/news/releases/mindfulness-and-meditation-need-more-rigorous-study.html

**Adverse effects (Britton and others)**
- Lindahl, Britton et al. 2017 (PLoS ONE), "The varieties of contemplative experience". `[opened via summariser]` Interviews with Western Buddhist meditators and teachers across Theravada, Zen and Tibetan traditions; 59 challenging experiences in seven domains (cognitive, perceptual, affective, somatic, conative, sense of self, social); effects ranged from days to more than a decade; "An experience that is positive and desirable in one situation may become a burden in another." Not designed to estimate prevalence ("not designed to estimate how common those experiences are among all meditators"). Causality assessed with FDA-style methods; 26 influencing factors are "testable hypotheses". URL: https://www.brown.edu/news/2017-05-24/experiences (press page; the paper is at https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5443484/, not opened).
- Schlosser et al. 2019 (PLoS ONE). `[opened via summariser]` 1,232 meditators with at least two months' experience; 25.6% reported a particularly unpleasant meditation-related experience (anxiety, fear, distorted emotions or thoughts, altered sense of self or world); more common in men, non-religious, retreat attendees, and those who practise only "deconstructive" styles. Cross-sectional; one question; no mental-health history; cannot infer cause. URL: https://www.sciencedaily.com/releases/2019/05/190509142724.htm
- Van Dam: per the press release, fewer than 25% of meditation trials as of 2015 monitored for negative experiences. A systematic review (Farias 2020) was searched but the page would not open.

**Strength:** meditation changes brain activity during practice and may relate to mind-wandering measures: **moderate to contested**; durable structural changes from standard 8-week mindfulness courses: **weak/contested** (Kral non-replication); a measurable signature of "enlightenment": **not established; I found no evidence either way**; adverse effects are real and underestimated but prevalence is unknown: **moderate on existence, contested on rate**.

**Limits:** every positive finding is cross-sectional, small, or single-case; self-report is central; "enlightenment" has no agreed operational definition in these papers; I did not search the post-2024 literature beyond the jhana case study.

### How these bear on the notebook's flourishing question `[inference]`
- If interoception is unevenly accurate and badly measured, how does a tradition's body-based practice get its "data" about whether it works?
- Lonely people die sooner is a population finding. The oxytocin story was a proposed mechanism for it. With the mechanism largely unsupported in humans, what is left of the bridge between "bonding" biology and the claim that connection matters?
- If a quarter of regular meditators in one survey report a particularly unpleasant experience, and no signature of "success" is known, how would anyone know if a practice was going well?
- Does the absence of any "enlightenment signature" matter for a notebook that wants to know what a flourished life looks like, or is that measurement the wrong place to look?

---

## Where the popular version is wrong

1. **Fear is not "in the amygdala".** The amygdala is central to defence and salience, but SM (no amygdala function) felt panic from CO2, and a large imaging meta-analysis found no fear-specific amygdala region. LeDoux, who built the classic fear-amygdala story, now says the amygdala "is not itself responsible for the experience of fear".
2. **"BNST = anxiety, amygdala = fear" is a hypothesis, not a settled division.** Reviewers of the imaging and mechanistic literature call the two regions "more alike than different".
3. **Left-brain/right-brain as personality types** is not supported. Lateralisation is local, and the split-brain work shows specific functions, not global types.
4. **The self is not simply "split in two" by cutting the callosum.** Perception is split, action largely unified, and whether there are one or two subjects is open.
5. **The interpreter** is vivid but rests on a small number of patients; the 2020 joint review by researchers on both sides does not even discuss it.
6. **Lizard brain.** Comparative neuroscientists reject the layered "reptile inside" model. It survives in psychology textbooks (14 of 20 covered it; 86% of those had an inaccuracy, per Cesario via Salon).
7. **PFC as a brake on the amygdala** holds in a weaker form: reappraisal reduces amygdala activity, but one meta-analysis found vmPFC, the usual "brake", was not recruited.
8. **Panksepp has seven systems, not five, and the one Mars called EXPLORE is SEEKING.** Even among its supporters the number is unsettled.
9. **Oxytocin is not a reliable trust or love molecule** in humans; vole receptor knockouts still bond.
10. **Polyvagal theory** is widely used clinically, but expert critics say the physiological and evolutionary premises do not hold.
11. **Meditation changes your brain** is stronger in popular press than in controlled structural studies (Kral 2022).

## Plainly, what in Mars's list was wrong or outdated

- "Amygdala mediating anxiety": outdated and over-simple. The amygdala is a threat and salience hub, not a fear or anxiety centre; the BNST-for-anxiety refinement is itself contested.
- "5 mammalian emotional structures (PLAY, EXPLORE, CARE...)": wrong in number and in one name. Panksepp lists seven: SEEKING, RAGE, FEAR, LUST, CARE, PANIC/GRIEF, PLAY. There is no EXPLORE.
- "Prefrontal cortex vs lizard brain": the lizard-brain half is the part rejected by comparative neuroscience. The PFC half survives only as a regulation relationship, not a fight between a rational layer and a reptile.
- "Corpus callosum role": fine as a topic. The accompanying popular story (hemispheres as two personalities) is what needs correcting.

## What I could not open

- PMC and PubMed pages began returning a CAPTCHA mid-session, so the following were not read directly: Philippi 2012 paper (press page only), Brewer 2011 full text (Oxford repository abstract only), Lutz 2004 sample size, Farias 2020, Van Dam 2018 full paper (press release only), Panksepp & Burgdorf 2003, Grossman 2023 abstract (title and one line only).
- Cesario, Johnson & Eisthen 2020: SAGE full text failed. I read only abstract-level summaries and a Salon report.
- MacLean's own writing; Panksepp & Biven 2012 (book); Gazzaniga & LeDoux 1978; Sperry 1968 and Gazzaniga's original P.S. paper.
- Porges's replies to critics; the full 2026 "Untenable" paper; Neuhuber & Berthoud.
- Leng & Ludwig 2016; meta-analyses of oxytocin and cooperation; autism oxytocin trials.
- Davis et al. rodent BNST work; Craig, Critchley, Seth on interoception; Berridge on wanting vs liking; developmental "imbalance" models of adolescent control.
- The 2026 "McGill refutes lizard brain" item: redirect loop, content unknown.
- Everything read through WebFetch is a summary; quotes need reopening before exact citation.
- Not checked: whether anything newer than about mid-2026 overturns these points.

## Three surprising findings

1. **SM is fearless toward snakes and haunted houses but panics under CO2.** Feinstein 2013: all three amygdala-lesion women panicked, against 3 of 12 healthy women, and the authors suggest an intact amygdala may normally inhibit panic. The "fear centre" being absent made one kind of terror easier, not impossible.
2. **Oxytocin-receptor knockout prairie voles still pair-bond and rear pups** (Berendzen 2023), though the receptor was the flagship explanation for monogamy.
3. **Psychology textbooks themselves carry the lizard-brain myth.** Cesario et al., via Salon, reported 14 of 20 intro textbooks (2009 to 2017) covered brain evolution and 86% of those contained an error of this kind, while the comparative experts they cite are described as unanimous against it. (Salon's report, not the paper; reopen before relying on the numbers.)
