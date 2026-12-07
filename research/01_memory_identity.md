# 01: Memory and identity in advanced Alzheimer's disease: destroyed, or present but inaccessible?

Research notes for the working paper "Rescue at the advanced stage of Alzheimer's disease: a speculative roadmap".
Compiled 2026-12-07.

**How these notes were verified.** Each entry was checked against at least one search result showing the bibliographic record (PubMed, PMC, publisher, or institutional repository). Where I opened the full text, I say so. Items marked **UNVERIFIED** are things I could not confirm before the web-search budget ran out. Do not cite them without checking.
"Abstract-level" means the numbers come from the abstract or the indexed record, not the full paper.

Evidence levels: human RCT / human observational / human neuropathology (autopsy) / case reports / animal / in vitro / review or theory.

---

## 0. Bottom line

1. **Animal evidence:** in mice, a memory can still be stored after the animal can no longer retrieve it ("silent engrams"). This holds for early-stage AD models and for drug-induced amnesia. Nothing tests this at an advanced stage, and nothing tests it in humans.
2. **Human evidence in severe dementia:** several observations fit the view that some information is still stored but cannot be accessed:
   - paradoxical lucidity (a first prospective study reports caregiver-logged lucid events in about 62% of patients with moderate-to-severe dementia);
   - preserved musical, procedural and emotional memory;
   - preserved trait self-knowledge;
   - cognitive fluctuations.
   None of these is strong evidence. Most come from case reports, caregiver reports, or small samples.
3. **Neuropathology works against the hopeful reading in the places that matter most for episodic memory.** At severe dementia (CDR 3), about 90% of layer II entorhinal neurons are gone. That layer is the main input to the hippocampus. CA1 neurons are cut by about 68% (Gómez-Isla 1996; West 1994).
   Neocortex fares better. One stereology study found no significant loss of total neocortical neurons in severe AD (about 6%, Regeur 1994). But this is disputed: other work finds large regional losses (Gómez-Isla 1997; Andrade-Moraes 2013).
   Loss of synapses, rather than plaques, tracks cognition best (Terry 1991; DeKosky & Scheff 1990). Synapses can in principle be regrown; dead neurons cannot.
4. **Some of what looks like "advanced AD" in a given person may not be AD, or may be partly reversible.**
   - About 29% of clinically diagnosed probable AD fails autopsy criteria at the standard threshold (Beach 2012).
   - Delirium is superimposed on dementia in 22–89% of cases (Fick 2002).
   - Real reversal of dementia is rare, however: about 0.6% of cases (Clarfield 2003).
   - The one nursing-home RCT that cut anticholinergic burden found no gain in cognition (Kersten 2013).

---

## 1. Silent engrams (animal)

### 1.1 Roy et al. 2016: optogenetic engram activation restores recall in early-AD mice
- **Claim:** In early-AD transgenic mice that fail natural-cue recall, direct optogenetic activation of hippocampal (dentate gyrus) engram cells brings the memory back. Natural recall can also be restored for longer periods by inducing LTP at perforant-path→DG engram synapses, which restores spine density.
- **Citation:** Roy DS, Arons A, Mitchell TI, Pignatelli M, Ryan TJ, Tonegawa S. Memory retrieval by activating engram cells in mouse models of early Alzheimer's disease. *Nature* 2016;531:508–512. doi:10.1038/nature17172. PMC4847731.
- **Evidence level:** animal (APP/PS1 at about 7 months, before plaques; replicated in two further early-AD models, including 3xTg).
- **Key numbers:** the defect is reduced dendritic spine density on engram cells. Ablating the engram cells abolishes the rescue.
- **Caveats:**
  - These are early-stage models, before major neuron loss.
  - Optogenetics cannot be used in humans today (MIT news release).
  - Activating the engram directly did not by itself restore recall from natural cues. Natural recall needed the spine/LTP intervention.
  - Transgenic mice do not show the heavy neuron loss of human Braak V–VI.
- **Why it matters for the advanced stage:** It is the proof of principle that "amnesia" can be a failure of retrieval while storage remains. The open question is how long the stored trace outlives the loss of spines before the neurons themselves die. No one has tested this at an advanced stage.

### 1.2 Ryan et al. 2015: engrams survive retrograde amnesia
- **Claim:** After protein-synthesis-inhibitor amnesia, engram cells lose their potentiation and extra spines. Optogenetic activation still retrieves the memory, which matches the engram-specific connectivity that remains.
- **Citation:** Ryan TJ, Roy DS, Pignatelli M, Arons A, Tonegawa S. Engram cells retain memory under retrograde amnesia. *Science* 2015;348(6238):1007–1013. doi:10.1126/science.aaa5542.
- **Evidence level:** animal.
- **Caveats:** This is a pharmacological amnesia model, not neurodegeneration. The interpretation (memory stored in the connectivity pattern, not in synaptic strength) is debated.
- **Why it matters:** It suggests that information may sit in which neurons connect to which, more than in how strong those connections are. A rescue strategy would then need to save the cells and their wiring, not necessarily rebuild normal synaptic strength first.

### 1.3 Perusini et al. 2017: DG engram stimulation in APP/PS1 mice
- **Claim:** Optogenetic stimulation of dentate gyrus ensembles that encoded a contextual fear memory increased retrieval in AD mice, and made it easier to reactivate the original encoding ensemble.
- **Citation:** Perusini JN, et al. Optogenetic stimulation of dentate gyrus engrams restores memory in Alzheimer's disease mice. *Hippocampus* 2017;27(10):1110–1122. doi:10.1002/hipo.22756. PMID 28667669.
- **Evidence level:** animal (APP/PS1 × ArcCreERT2). Abstract-level only.
- **Why it matters:** An independent lab replicated the silent-engram rescue concept.

### 1.4 Poll et al. 2020: interference, not erasure
- **Claim:** In an AD-like mouse model, the CA1 engram is still partly reactivated during recall. A competing "novelty-like" ensemble interferes with it and causes the recall to fail. Damping that ensemble rescues recall. Creating the ensemble artificially in healthy mice impairs recall.
- **Citation:** Poll S, et al. Memory trace interference impairs recall in a mouse model of Alzheimer's disease. *Nature Neuroscience* 2020;23(8):952–958. doi:10.1038/s41593-020-0652-4.
- **Evidence level:** animal.
- **Why it matters:** It is a second, separate mechanism by which a stored memory can be hidden by noise rather than lost. It fits the human network hyperexcitability data (section 4.2).

### 1.5 Neurogenesis and engram rescue (2022)
- **Claim:** In FAD mice, increasing adult neurogenesis restored new neurons in the engram, spine density and transcriptional signature, and rescued memory.
- **Citation:** *Journal of Experimental Medicine* 2022;219(9):e20220391. **Authors UNVERIFIED** (seen only as a PDF link, rupress.org jem_20220391).
- **Evidence level:** animal.
- **Caveat:** Whether adult neurogenesis happens in the human hippocampus at all remains disputed.

### 1.6 Gaps
- I found **no published study** of engram rescue in late-stage models with heavy neuron loss. Treat "silent engrams in human advanced AD" as a hypothesis.
- Human analogues of stimulating memory circuits:
  - **Fornix DBS (ADvance phase II):** a randomized, double-blind, sham-controlled trial in 42 people with **mild** AD. It was powered for safety, not efficacy, and met no primary efficacy outcome. A post-hoc analysis found possible benefit in patients aged 65 or older (n=30) and a trend toward harm in those under 65 (n=12). Citation: Lozano AM, et al., *J Alzheimers Dis* 2016 (PMC search result; **author order and page numbers UNVERIFIED**).
  - **Theta-burst entorhinal microstimulation in epilepsy patients:** Titiz et al. 2017 *eLife*. **UNVERIFIED.**

---

## 2. Paradoxical / terminal lucidity

### 2.1 Mashour et al. 2019: framing paper (full text read)
- **Claim:** Unexpected, spontaneous, meaningful communication or connectedness in people with severe dementia ("paradoxical lucidity", PL) suggests that dementia has a *reversible, functional* component as well as an irreversible structural one. The authors propose network-level explanations, such as recovery dynamics in complex networks and release of suppressed hubs. They label these explanations "speculative".
- **Citation:** Mashour GA, Frank L, Batthyany A, Kolanowski AM, Nahm M, Schulman-Green D, Greyson B, Pakhomov S, Karlawish J, Shah RC. Paradoxical lucidity: A potential paradigm shift for the neurobiology and treatment of severe dementias. *Alzheimer's & Dementia* 2019;15(8):1107–1114. doi:10.1016/j.jalz.2019.04.002.
- **Evidence level:** review and theory, resting on case collections.
- **Key numbers quoted in the paper:**
  - **Duration** (Batthyány, 38 cases): under 10 minutes 3%; 10–30 minutes 16%; 30–60 minutes 24%; several hours 29%; one day 11%; several days 5%.
  - **Timing before death, Batthyány (38 cases):** within 1 day 44%; 2–3 days 31%; 4–7 days 6%.
  - **Timing before death, Nahm (49 cases, many with dementia):** last day 43%; 2–7 days 41%; 8–30 days 10%.
- **Caveats stated by the authors:** "limited to anecdote and case study and is subject to selection bias and recall bias". There is no validated scale for PL. The authors also warn that families and clinicians eager to bring back the "then self" may overestimate the benefit of interventions.
- **Companion piece:** Eldadah BA, et al. Lucidity in dementia: a perspective from the NIA. *Alzheimer's & Dementia* 2019;15(8):1104–1106. It sets out the NIA's interest and research directions. Page numbers come from a search result; full text not opened.
- **Why it matters for the advanced stage:** This is the only class of observation made directly in *severe* dementia that suggests information and an integrated self can still be expressed, even briefly.

### 2.2 Tollock et al. 2025: first prospective multi-site study (abstract read)
- **Claim:** In patients with moderate-to-severe dementia and a life expectancy under 12 months, caregivers logged "perceived mental clarity" in 61.6% of patients.
- **Citation:** Tollock M, Leontovich N, Gonzalez A, Parnia S. A Multi-Site Prospective Study of Paradoxical Lucidity in Moderate to Severe Dementia. *Innovation in Aging* 2025;9(Suppl 2):igaf122.2914. doi:10.1093/geroni/igaf122.2914. PMC12761273.
- **Evidence level:** human observational, prospective. Conference abstract only.
- **Key numbers:**
  - 1,768 screened; 1,405 eligible; **151 enrolled (10.7% of eligible; 58.6% declined)**.
  - 93 of 151 (61.6%) had at least one event; 267 events in total.
  - Event types: orientation to events 67.8%; return of old memories 34.8%; return of functional abilities 27.7%; nonverbal communication 25.1%; "terminal lucidity" 4.1%.
  - 9.7% of reports were hallucinations or delusions, separated out as not consistent with reality.
  - Possible triggers: music, anniversaries, emotional distress, and medication changes (immunomodulators, antihistamines).
- **Caveats:**
  - Strong selection bias: families who notice lucidity may be more likely to enrol.
  - Caregiver logs, not blinded clinical assessment.
  - The abstract does not make clear whether the percentages refer to people or to events.
  - Conference abstract, not peer-reviewed in full.
- **Why it matters:** "Return of old memories" (about 35%) and "return of functional abilities" (about 28%) in moderate-to-severe dementia point to retrieval of stored content. The medication-change triggers are worth chasing because they could be tested.

### 2.3 Griffin et al. 2022: caregiver survey (full text page read)
- **Citation:** Griffin JM, Kim K, Gaugler JE, Biggar VS, Frangiosa T, Bangerter LR, Batthyany A, Finnie DM, Lapid MI. Caregiver appraisals of lucid episodes in people with late-stage Alzheimer's disease or related dementias. *Alzheimer's & Dementia: DADM* 2022;14(1):e12313. doi:10.1002/dad2.12313.
- **Evidence level:** human observational, cross-sectional survey.
- **Key numbers:** 538 of 3,569 invited caregivers responded. Of 480 eligible, **294 (61.1%) reported witnessing at least one lucid episode**. 479 episodes were reported.
- **Caveats:** Low response rate (about 15%). Self-selection. Retrospective recall. No verification.
- **Why it matters:** The figure of about 60% agrees with Tollock, despite completely different designs.

### 2.4 Batthyány & Greyson 2021 (survey of witnesses)
- **Citation:** Batthyány A, Greyson B. Spontaneous remission of dementia before death: results from a study on paradoxical lucidity. *Psychology of Consciousness: Theory, Research, and Practice* 2021 (online 2020). doi:10.1037/cns0000259.
- **Evidence level:** case collection from a survey.
- **Key numbers:** one secondary source reports detailed case reports on **124 patients**. **UNVERIFIED in the primary text:** the PDF link returned 404. Secondary sources disagree about who the respondents were (caregivers versus about 900 professional staff).

### 2.5 Nahm et al. 2012
- **Citation:** Nahm M, Greyson B, Kelly EW, Haraldsson E. Terminal lucidity: a review and a case collection. *Archives of Gerontology and Geriatrics* 2012;55(1):138–142. doi:10.1016/j.archger.2011.06.031.
- **Evidence level:** historical case collection (about 250 years of literature; Scientific American reports 81 references).
- **Caveat:** Strong publication and anecdote bias. The authors come from a parapsychology-adjacent centre (UVA Division of Perceptual Studies). That does not invalidate the cases, but it is a reason to rely on the prospective work in 2.2 and 2.6.

### 2.6 Gilmore-Bykovskyi programme (NIA-funded)
- **Prospective video study:** Gilmore-Bykovskyi A, et al. A prospective observational study of lucid episodes in advanced dementia. *Gerontologist* 2025;65(9):gnaf178. PMID 40748700. It uses longitudinal audiovisual observation in an inpatient hospice unit; the protocol is in BMJ Open 2024. **Results UNVERIFIED** (abstract not retrieved).
- **Pilot:** the pilot found video observation feasible and acceptable (PMID 38587070).
- **Framework paper:** Gilmore-Bykovskyi et al. *Alzheimer's & Dementia* 2023, doi:10.1002/alz.12709. It criticised the 2019 definition because "meaningfulness", "spontaneity" and "connectedness" are not defined.

### 2.7 Interpretation and counter-arguments
- **Evidence for retained information:** content that is coherent and specific to the person (names, old memories, apt remarks) cannot be produced by a network that has lost the information completely.
- **Counter-arguments:**
  1. Caregivers have strong emotional reasons to read meaning into ambiguous behaviour.
  2. Short bursts of near-normal speech can draw on overlearned semantic or procedural material, without the episodic memory the person seems to have recovered.
  3. Many events cluster just before death, possibly in a physiologically unusual brain state. This supports "the information is there" more than it supports "the information is reachable by treatment".
  4. No study has neuroimaging or EEG recorded during an episode.
  5. In Tollock 2025, about 10% of "lucid" reports were confabulation or hallucination, so caregiver logs contain noise.

---

## 3. Preserved memory systems in moderate-to-severe AD

### 3.1 Musical memory: Jacobsen et al. 2015
- **Claim:** Brain regions that encode long-term musical memory (caudal anterior cingulate and ventral pre-supplementary motor area) are the regions that show the least atrophy, hypometabolism and amyloid burden in AD. This offers an anatomical reason why musical memory survives.
- **Citation:** Jacobsen JH, Stelzer J, Fritz TH, Chételat G, La Joie R, Turner R. Why musical memory can be preserved in advanced Alzheimer's disease. *Brain* 2015;138(8):2438–2450. doi:10.1093/brain/awv135.
- **Evidence level:** human observational imaging. Musical memory regions were mapped in **healthy young** participants (7T fMRI) and then overlaid on AD atrophy, hypometabolism and amyloid maps (20 AD patients, 34 controls).
- **Caveats:**
  - Musical memory was not measured in the AD patients themselves; the overlap is inferred.
  - The accompanying commentary (Clark & Warren, *Brain* 2015) notes that the evidence on musical memory in AD rests on small case series with variable methods. It also notes that "musical memory" is not one thing: recognition, familiarity, and episodic memory for music differ.
- **Why it matters:** Parts of the cortex keep their content late into the disease. Music is a known trigger in lucidity reports (2.2) and could serve as a retrieval "key".

### 3.2 Cuddy & Duffin 2005: case EN
- **Citation:** Cuddy LL, Duffin J. Music, memory, and Alzheimer's disease: is music recognition spared in dementia, and how can it be assessed? *Medical Hypotheses* 2005;64:229–235.
- **Evidence level:** case report.
- **Key detail:** an 84-year-old woman with severe cognitive impairment (very low MMSE) recognised familiar melodies and noticed distorted ones. The authors call the contrast between her response to music and her MMSE "dramatic".
- **Caveat:** A single case.

### 3.3 Emotional memory outlasts the event: Feinstein 2010 and Guzmán-Vélez 2014
- **Feinstein 2010**
  - Citation: Feinstein JS, Duff MC, Tranel D. Sustained experience of emotion after loss of memory in patients with amnesia. *PNAS* 2010;107(17):7674–7679. doi:10.1073/pnas.0914054107. PMC2867870.
  - Evidence level: human experimental, n=5 hippocampal amnesics.
  - Finding: sadness and happiness induced by film clips persisted after explicit memory of the clips was gone.
- **Guzmán-Vélez 2014**
  - Citation: Guzmán-Vélez E, Feinstein JS, Tranel D. Feelings without memory in Alzheimer disease. *Cognitive and Behavioral Neurology* 2014;27(3):117–129. doi:10.1097/WNN.0000000000000020. PMC4175156.
  - Evidence level: human experimental, 17 probable AD patients and 17 controls.
  - Finding: patients kept elevated sadness and happiness well beyond their memory of the films. The less they remembered, the longer their sadness lasted (press summary). All 4 patients who recalled nothing reported sustained sadness, and 3 were still sad 30 minutes later.
- **Caveats:** Mild-to-moderate AD, not severe. Small samples. Self-reported mood.
- **Why it matters:** Experience reaches circuits (amygdala and related) that hold its affective trace without hippocampal episodic memory. The person keeps registering and being shaped by experience. This matters ethically ("someone is still there") and practically: affective channels may give access when episodic routes have failed.

### 3.4 Procedural and implicit learning
- **van Halteren-van Tilborg 2007**
  - Citation: van Halteren-van Tilborg IADA, Scherder EJA, Hulstijn W. Motor-skill learning in Alzheimer's disease: a review with an eye to the clinical practice. *Neuropsychology Review* 2007;17:203–212. doi:10.1007/s11065-007-9030-1. PMC2039835.
  - Finding: **all 23** studies reviewed found intact implicit motor-skill learning in AD.
- **2020 meta-analysis**
  - Citation: Procedural learning in individuals with amnestic MCI and Alzheimer's dementia: a systematic review and meta-analysis. *Neuropsychology Review* 2021;31:103–114. doi:10.1007/s11065-020-09449-1. PMC7889687. **Authors UNVERIFIED.**
  - Finding: 17 studies. Performance was not statistically equivalent to controls, but the difference was "clinically and statistically trivial". The authors conclude procedural learning "does appear to remain spared". They flag severity heterogeneity across studies.
- **Caveat:** Few studies include severe-stage patients, and some describe sparing only "until the disease progresses".
- **Why it matters:** Basal ganglia and cerebellar learning systems can still *acquire* new material. A rescued patient could relearn skills by implicit routes (errorless learning).

### 3.5 Self and identity
- **Klein, Cosmides & Costabile 2003**
  - Citation: Preserved knowledge of self in a case of Alzheimer's dementia. *Social Cognition* 2003;21(2):157–165. doi:10.1521/soco.21.2.157.21317.
  - Evidence level: case report (patient K.R.).
  - Finding: despite severe episodic and semantic loss, K.R.'s ratings of her own personality traits were accurate and reliable. They matched her caregiver's ratings and her own pre-illness self-description. She could not *update* them.
- **Eustache et al. 2013**
  - Citation: Eustache ML, Laisney M, Juskenaite A, Letortu O, Platel H, Eustache F, Desgranges B. Sense of identity in advanced Alzheimer's dementia: a cognitive dissociation between sameness and selfhood? *Consciousness and Cognition* 2013;22(4):1456–1467. doi:10.1016/j.concog.2013.09.009.
  - Evidence level: human observational, 16 AD patients from mild to severe and 16 institutionalised controls.
  - Finding: sense of identity was broadly preserved and stable over 2 weeks. Some qualitative features differed: self-knowledge was "frozen" in the past, probably because the episodic deficit prevents updating.
- **Why it matters:** Trait self-knowledge, the "who I am" summary, seems to be stored semantically and separately from episodic memory, and it outlasts it. If a rescue saved only what is still stored, the core of the person may still be present, but stuck at an earlier version.

---

## 4. Fluctuations ("good days and bad days")

### 4.1 Fluctuations occur in AD, less than in DLB
- **Escandon et al. 2010**
  - Citation: Escandon A, Al-Hammadi N, Galvin JE. Effect of cognitive fluctuation on neuropsychological performance in aging and dementia. *Neurology* 2010;74(3):210–217. PMC2809035.
  - Evidence level: human observational, n=511 (WashU ADRC). Fluctuations measured with an informant scale.
  - Finding: people with fluctuations scored lower on neuropsychological tests and were 4.6 times more likely to have dementia. In AD, fluctuations affect both clinical staging and test scores. Press coverage says up to about 15% of AD patients have them.
- **Walker et al. 2000:** the Clinician Assessment of Fluctuation was developed with 61 AD and 37 DLB patients (*Br J Psychiatry* 177:252). One secondary source puts fluctuating confusion at 80–90% in DLB and about 20% in AD (Kolbeinsson & Jonsson 1993). **The primary figures are UNVERIFIED.**
- **Why it matters:** If performance varies within days in the same brain, part of the deficit is *state-dependent*, governed by arousal, cholinergic tone or network state, rather than fixed by structure. The best performance a person shows is a lower bound on what the brain still holds.
- **Caveat:** Strong fluctuation should prompt a check for DLB co-pathology or delirium (section 6). It is not evidence that AD alone is reversible.

### 4.2 Network hyperexcitability as a reversible suppressor
- **Vossel et al. 2016**
  - Citation: Vossel KA, et al. (Mucke L among authors). Incidence and impact of subclinical epileptiform activity in Alzheimer's disease. *Annals of Neurology* 2016;80(6):858–870. PMID 27696483.
  - Evidence level: human observational. Overnight long-term EEG plus MEG.
  - Finding: subclinical epileptiform activity in **42.4% of AD patients versus 10.5% of controls**. Patients with it declined faster: MMSE fell 3.9 versus 1.6 points per year.
  - Caveat: The patients were early-stage. The trials of antiepileptic drugs (levetiracetam) are small.
- **Why it matters:** This is a human counterpart of the mouse "interference" mechanism (1.4). It is a *functional* suppressor that could be treated.

---

## 5. Pathology does not map one-to-one onto cognition: how much is actually gone?

### 5.1 Neuron loss in the medial temporal lobe (strongly against)
- **Gómez-Isla et al. 1996**
  - Citation: Gómez-Isla T, Price JL, McKeel DW, Morris JC, Growdon JH, Hyman BT. Profound loss of layer II entorhinal cortex neurons occurs in very mild Alzheimer's disease. *J Neurosci* 1996;16(14):4491–4500. PMC6578866.
  - Evidence level: human neuropathology (stereology), n=20.
  - Findings, compared with controls (about 650,000 layer II neurons and about 7 million in the whole entorhinal cortex):
    - **very mild AD (CDR 0.5):** layer II −60%, layer IV −40%;
    - **severe AD (CDR 3):** layer II **about −90%**, layer IV about −70%.
  - Caveat: Small n.
  - Why it matters: by the advanced stage, the main cortical input to the hippocampus is almost entirely gone. Any hippocampus-dependent retrieval of episodic memory faces a severed input path.
- **West et al. 1994**
  - Citation: West MJ, Coleman PD, Flood DG, Troncoso JC. Differences in the pattern of hippocampal neuronal loss in normal ageing and Alzheimer's disease. *Lancet* 1994;344:769–772.
  - Finding: CA1 neurons about 4.40 × 10⁶ in AD versus 14.08 × 10⁶ in controls, **about 68% lower**. Normal ageing shows almost no CA1 loss. (Abstract numbers; n=7 AD.)
- **Gómez-Isla et al. 1997**
  - Citation: Gómez-Isla T, Hollister R, West H, et al. Neuronal loss correlates with but exceeds neurofibrillary tangles in Alzheimer's disease. *Ann Neurol* 1997;41(1):17–24.
  - Evidence level: human neuropathology (stereology of the superior temporal sulcus), 34 AD versus 17 controls.
  - Finding: neuron loss rises with disease duration and **exceeds the number of tangles many times over**. Plaques do not track neuron loss. (Abstract-level.)
  - Against: association cortex is also substantially lost.
- **Andrade-Moraes et al. 2013**
  - Citation: Andrade-Moraes CH, et al. Cell number changes in Alzheimer's disease relate to dementia, not to plaques and tangles. *Brain* 2013;136(12):3738–3752. doi:10.1093/brain/awt273.
  - Evidence level: human neuropathology (isotropic fractionator). Very small groups (about 5 controls, 4 asymptomatic AD).
  - Finding: neuron numbers were greatly reduced in the hippocampus and cerebral cortex of *demented* AD patients, but not in people who had AD pathology without symptoms.
  - Ambivalent: neuron loss, not the lesions, marks dementia. That is bad news for severe AD, and good news that pathology without neuron loss is compatible with intact cognition.

### 5.2 Neocortex may be relatively spared in total numbers (cautiously in favour)
- **Regeur et al. 1994**
  - Citation: Regeur L, Jensen GB, Pakkenberg H, Evans SM, Pakkenberg B. No global neocortical nerve cell loss in brains from patients with senile dementia of Alzheimer's type. *Neurobiol Aging* 1994;15(3):347–352.
  - Evidence level: human neuropathology (stereology). 11 women with **severe** dementia of the Alzheimer type versus 10 controls.
  - Finding: about 16.9 billion neocortical neurons versus about 18.1 billion, a 6% difference that is not significant. Cortical volume was about 14% lower, entirely from thinner cortex.
- **Caveats:**
  - Small n.
  - A same-issue commentary is titled "Lack of neocortical nerve cell loss in Alzheimer's disease: reality or methodological artifact?" (Mufson & Benzing; content not read).
  - Global counts can hide large *regional* losses (Gómez-Isla 1997).
- **Why it matters:** If most neocortical neurons survive even in severe dementia, then semantic memory, self-knowledge and skills, which are stored in cortex, may sit in neurons that are still alive but disconnected. Synapse loss (5.3) would fit that picture. **This is the single most important quantitative question for the paper, and the evidence conflicts.**

### 5.3 Synapse loss is the best correlate of cognition
- **Terry et al. 1991**
  - Citation: Terry RD, Masliah E, Salmon DP, Butters N, DeTeresa R, Hill R, Hansen LA, Katzman R. Physical basis of cognitive alterations in Alzheimer's disease: synapse loss is the major correlate of cognitive impairment. *Ann Neurol* 1991;30(4):572–580. PMID 1789684.
  - Finding: midfrontal and inferior parietal synapse density, together with plaques, correlated with the Dementia Rating Scale at about r=0.96. Plaques contributed only about a quarter of that. (Abstract fragment; verify before quoting r.)
- **DeKosky & Scheff 1990**
  - Citation: DeKosky ST, Scheff SW. Synapse loss in frontal cortex biopsies in Alzheimer's disease: correlation with cognitive severity. *Ann Neurol* 1990;27(5):457–464. PMID 2360787.
  - Evidence level: biopsies in 8 patients with mild-to-moderate AD.
  - Finding: synapse counts correlated with MMSE. Surviving synapses grew larger, which kept total contact area roughly constant (compensation). By end stage, both number and contact area fall.
- **Nelson et al. 2012**
  - Citation: Nelson PT, Alafuzoff I, Bigio EH, et al., Beach TG. Correlation of Alzheimer disease neuropathologic changes with cognitive status: a review of the literature. *J Neuropathol Exp Neurol* 2012;71(5):362–381. doi:10.1097/NEN.0b013e31825018f7.
  - Finding: among the classic lesions, the load of *neocortical tangles* tracks cognitive severity best. Plaques track it poorly.
- **Why it matters:** Synapses are dynamic and can be regrown. The mouse rescue in 1.1 worked through spines. A deficit carried mostly by synapses, sitting on neurons that survive, is in principle more rescuable than one carried by neuron death.

### 5.4 Tangle-bearing neurons can still work
- **Kuchibhotla et al. 2014**
  - Citation: Kuchibhotla KV, Wegmann S, Kopeikina KJ, et al., Hyman BT, Bacskai BJ. Neurofibrillary tangle-bearing neurons are functionally integrated in cortical circuits in vivo. *PNAS* 2014;111(1):510–514. doi:10.1073/pnas.1318807111.
  - Evidence level: animal (rTg4510 mice, two-photon imaging).
  - Finding: neurons carrying tangles in visual cortex kept normal orientation and direction tuning.
- **Counter-evidence:** Marinković 2019 and a *Nature Neuroscience* paper (doi:10.1038/s41593-018-0289-8; authors not checked) show that soluble tau silences neurons whether or not they carry tangles.
- **Why it matters:** A neuron with a tangle is not necessarily a dead neuron. The functional suppressor may be soluble tau, which can in principle be cleared.

### 5.5 Resilience: full pathology, intact cognition
- **Nun Study, Sister Mary**
  - Citation: Snowdon DA. Aging and Alzheimer's disease: lessons from the Nun Study. *Gerontologist* 1997;37(2):150–156. PMID 9127971.
  - Evidence level: case report.
  - Finding: Sister Mary had high cognitive scores until her death at 101 despite abundant plaques and tangles.
- **Nun Study and ACT, people with Braak V–VI who were not demented**
  - Citation: "Alzheimer disease pathology in subjects without dementia in 2 studies" (scholars.uky.edu). **Authors and journal UNVERIFIED.**
  - Finding: people with Braak V–VI pathology who were not demented made up **12% (Nun) and 8% (ACT) of the non-demented** group.
- **The 90+ Study**
  - Citation: PMC8357030 (**authors UNVERIFIED**).
  - Finding: of 235 people with intermediate or high AD neuropathologic change, **33% had normal cognition**. Dementia was linked to co-pathologies such as LATE/TDP-43, and to hypertension.
  - Study summaries also report that about 40% of people who were cognitively normal at death had plaques and tangles.
- **SuperAgers, Gefen et al. 2022**
  - Citation: Gefen T, et al. Integrity of neuronal size in the entorhinal cortex is a biologic substrate of exceptional cognitive aging. *J Neurosci* 2022. doi:10.1523/JNEUROSCI.0679-22.2022.
  - Finding: SuperAgers have larger layer II entorhinal neurons and fewer tangles. An earlier study found amnestic AD cases had about 100 times more entorhinal tangles than SuperAgers.
- **Caveats:**
  - Resilience is uncommon (estimates range from 5% to 40%, depending on definitions).
  - Resilient people usually lack the *neuron loss* and *co-pathologies*, not the plaques. Resilience is therefore evidence that plaques and tangles are survivable. It is not evidence that a severely demented brain still holds a hidden intact mind.
  - In severe dementia, co-pathologies (TDP-43, vascular disease, Lewy bodies) are very common. Each would need its own fix.

---

## 6. Misdiagnosis and reversible contributors

### 6.1 Clinical "AD" is often not, or not only, AD
- **Beach et al. 2012**
  - Citation: Beach TG, Monsell SE, Phillips LE, Kukull W. Accuracy of the clinical diagnosis of Alzheimer disease at National Institute on Aging Alzheimer Disease Centers, 2005–2010. *J Neuropathol Exp Neurol* 2012;71(4):266–273. doi:10.1097/NEN.0b013e31824b211b. PMID 22437338.
  - Evidence level: human clinico-pathological study, 919 autopsied demented subjects (NACC).
  - Findings:
    - Sensitivity 70.9–87.3% and specificity 44.3–70.8%, depending on criteria.
    - With "probable AD" against moderate or frequent CERAD plaques plus Braak III–VI, both were **about 71%**. So about 29% of clinically probable AD lacked adequate AD pathology.
    - Conversely, 39% of dementias not diagnosed as AD did have AD pathology.
  - Caveats:
    - These are expert research centres; community diagnosis is likely worse.
    - "Not AD" usually means another *neurodegenerative* disease (FTLD, LATE/hippocampal sclerosis, DLB, vascular disease), not a reversible condition. The breakdown was not verified in the full text.
- **Why it matters:** In any individual labelled "advanced AD", the biology may differ. A rescue roadmap must begin with biomarker-confirmed diagnosis (amyloid and tau PET or plasma p-tau217) and a search for co-pathology.

### 6.2 Delirium superimposed on dementia (DSD)
- **Fick, Agostini & Inouye 2002**
  - Citation: Delirium superimposed on dementia: a systematic review. *J Am Geriatr Soc* 2002;50(10):1723–1732. PMID 12366629.
  - Evidence level: systematic review of observational studies.
  - Finding: DSD prevalence was **22–89%** among people with dementia aged 65 or older, in hospital and community settings.
- **Fong et al. 2009**
  - Citation: Fong TG, Jones RN, Shi P, et al., Inouye SK. Delirium accelerates cognitive decline in Alzheimer disease. *Neurology* 2009;72(18):1570–1575. PMID 19414723. PMC2677515.
  - Evidence level: human observational. 72 of 990 AD patients had delirium.
  - Finding: decline sped up from about 2.5 to about 4.9 points per year (on the Blessed scale) after an episode of delirium. Observational, so not causal.
- **Why it matters:**
  - Some of the "severity" seen at a given moment may be delirium. Delirium is treatable, and part of what it costs can be recovered.
  - But delirium also seems to cause lasting extra decline. Preventing it is part of preserving what remains.
  - **UNVERIFIED:** how many DSD episodes fully resolve. Cole et al. 2009, *Age Ageing*, on persistent delirium, was not checked.

### 6.3 Anticholinergic burden
- **Kersten et al. 2013**
  - Citation: Kersten H, et al. Cognitive effects of reducing anticholinergic drug burden in a frail elderly population: a randomized controlled trial. PMID 22982689. Journal (*J Gerontol A Biol Sci Med Sci*?) **UNVERIFIED.**
  - Evidence level: **human RCT**, single-blind, 22 Norwegian nursing homes, n≈101, 8 weeks. Severe dementia was excluded.
  - Finding: the anticholinergic score fell, but **cognition did not improve**.
- **Cochrane review (CD015405, 2023):** the evidence that deprescribing improves cognition is "very uncertain" and "very short-term".
- **Counter-evidence to optimism:** This is the strongest direct test, and it was negative. Removing anticholinergic drugs is still good practice and should be the baseline in any rescue protocol, but it is not shown to restore function.

### 6.4 Reversible dementias overall
- **Clarfield 2003**
  - Citation: Clarfield AM. The decreasing prevalence of reversible dementias: an updated meta-analysis. *Arch Intern Med* 2003;163:2219–2229.
  - Finding: potentially reversible causes in 9% of cases, but **actual reversal in about 0.6%** (0.29% partial, 0.31% full).
  - Strong counter-evidence: dementia that is truly reversible is rare.

### 6.5 Normal-pressure hydrocephalus
- NPH is often misdiagnosed as AD (Alzheimer's Association fact sheet). AD co-pathology is common in iNPH.
- Evidence on shunt response when AD is also present is mixed:
  - Golomb 2000 (n=56): AD pathology did not strongly change shunt response;
  - a 2010 study: no shunt response when AD pathology was present;
  - a 2023 study: patients with iNPH plus AD did not keep their initial gains.
- **Primary citations UNVERIFIED** (seen only in search summaries).

### 6.6 Not covered for lack of search budget (UNVERIFIED)
- Depression with cognitive impairment ("pseudodementia").
- Correcting hearing or vision loss in severe dementia.
- B12 deficiency and thyroid disease.
- Sleep apnoea.
- Pain and infection as delirium triggers.
- Recovery after stopping benzodiazepines or antipsychotics.

---

## 7. Synthesis for the paper

**Most in favour of rescue (ranked by strength of evidence):**
1. Synapse loss, more than plaques, is the substrate of cognitive loss (strong human data). Synapses can be regrown in mice with engram rescue.
2. Total neocortical neuron numbers may be relatively preserved even in severe dementia (one stereology study; disputed). If that holds, the cortical stores of semantic memory, self-knowledge and skills could survive.
3. Lucid events reported in about 60% of moderate-to-severe dementia, in two independent designs: prospective (Tollock 2025) and survey (Griffin 2022). About 35% of reports involve old memories returning and about 28% involve abilities returning. Some events had possible drug or music triggers.
4. Musical, emotional, procedural memory and trait self-knowledge are preserved in late AD (case reports and small samples, consistent across them).
5. Three functional suppressors could each be treated: network hyperexcitability (42% subclinical epileptiform activity), soluble tau silencing, and engram interference. Each is a lever that does not require regrowing neurons.
6. Diagnostic and co-morbidity noise: about 29% of clinical AD is pathologically not AD, and delirium affects 22–89%. Part of the observed severity is not fixed AD damage.

**Strongest counter-evidence:**
1. About 90% loss of layer II entorhinal neurons and about 68% loss of CA1 neurons at the severe stage. The path for hippocampal episodic retrieval is largely *physically gone*. Episodic memories that depended on it, especially recent ones, are probably lost for good, whatever their cortical traces.
2. Every silent-engram rescue was done in *early-stage* mouse models without neuron loss.
3. Lucidity data come from caregivers, are selected and unblinded, and cluster near death. There is no physiological recording.
4. Measures that should have reversed decline mostly did not: true reversal of dementia in about 0.6% of cases; no cognitive gain from anticholinergic deprescribing.
5. Resilient people avoid *neuron loss*. That is a different situation from a severe-stage brain that already shows dementia.

**A defensible thesis:** What survives into the advanced stage is probably uneven:
- **likely retained:** cortical semantic and self-knowledge, procedural skills, emotional associations, and remote overlearned memories;
- **probably not retained:** hippocampus-dependent episodic memories from recent decades, and the ability to form new episodic memories without regrowing the entorhinal and hippocampal circuit.

Rescue would then mean (a) removing functional suppressors so the stored cortical content can be reached, and (b) relearning through implicit and affective routes. It would not mean restoring the full autobiographical self.

**Priority checks to do next (UNVERIFIED items):**
- Regional neocortical neuron counts at Braak VI, which would resolve the Regeur versus Gómez-Isla conflict.
- Results of the Gilmore-Bykovskyi 2025 *Gerontologist* study.
- Batthyány & Greyson primary numbers.
- Cole 2009 (persistence of delirium).
- Titiz 2017 and other human memory-stimulation work.
- Whether any engram study exists in aged, neuron-losing models.
