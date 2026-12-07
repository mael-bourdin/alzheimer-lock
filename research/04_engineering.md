# 04 — Engineering approaches to restoring memory function in advanced Alzheimer's disease

*Research notes for "Rescue at the advanced stage of Alzheimer's disease: a speculative roadmap". Compiled 2026-12-07.*

## How to read these notes

- **Verified** means I opened the source or its abstract/registry record, or a search result quoted it directly, and the number below matches what I saw. The URL listed is the one I actually saw.
- **UNVERIFIED** means the item comes from memory or from secondary coverage only. Check it before citing.
- **Evidence levels:**
  - E1: RCT or meta-analysis of RCTs.
  - E2: controlled trial that is small, crossover or within-subject.
  - E3: uncontrolled or open-label pilot.
  - E4: proof of concept in non-AD patients (for example, epilepsy patients with implanted electrodes).
  - E5: animal or tissue study, or a technical demonstration.
  - E6: concept or modelling.
- **Search-budget note.** The session's web-search quota ran out near the end of this research. A few items I meant to check (Koch 2022 precuneus rTMS, 2025 speech-BCI papers, Hamani 2008, Leoutsakos 2018) are therefore marked UNVERIFIED.

---

## 0. Framing: what "engineering rescue" can and cannot mean at the advanced stage

These approaches differ by what they assume is still present in the brain:

1. **Boost encoding and consolidation in the remaining tissue.** This covers stimulation, prostheses and sleep enhancement. It needs surviving hippocampal and entorhinal circuitry. Almost all positive human data come from epilepsy patients, healthy older adults or people with mild AD and MCI.
2. **Re-access memories that are stored but hard to retrieve.** This covers cue-based aids, lifelogging and reminiscence. It assumes some of the failure is in retrieval rather than storage. It is the most promising route at moderate stages; see SenseCam below.
3. **Replace storage outside the brain.** This covers external memory, digital aids and procedural relearning. It does not depend on the integrity of the medial temporal lobe (MTL). For advanced AD, it is the only route with direct supporting evidence today.
4. **Read out the information that remains.** This covers connectomics and in-vivo synaptic imaging. Today it is measurement only. No one has yet read a non-trivial memory from tissue, even in animals.

A recurring pattern runs through this file. **Several stimulation studies find larger effects in the more impaired subjects**: Grover 2022, Roeder 2024, and possibly the severe-AD fornix DBS series. **Every large controlled trial in AD, however, has failed its primary endpoint**: ADvance (fornix DBS) and HOPE (40 Hz sensory stimulation). Where a subgroup signal exists, it points to *milder* disease (HOPE), not more advanced disease.

---

## 1. Hippocampal memory prosthesis (Berger / Song / Hampson / Deadwyler — the MIMO and MDM line)

### 1.1 Hampson et al. 2018 — first human hippocampal prosthesis

- **Claim:** Electrical stimulation patterns derived from a multi-input multi-output (MIMO) model of the patient's own CA3→CA1 firing, delivered to CA1 during encoding, improved delayed match-to-sample (DMS) and delayed recognition memory in epilepsy patients.
- **Citation:** Hampson RE, Song D, Robinson BS, Fetterhoff D, Dakos AS, Roeder BM, She X, Wicks RT, Witcher MR, Couture DE, Laxton AW, Munger-Clary H, Popli G, Sollman MJ, Whitlow CT, Marmarelis VZ, Berger TW, Deadwyler SA. *Developing a hippocampal neural prosthetic to facilitate human memory encoding and recall.* **J Neural Eng** 2018;15(3):036014. DOI 10.1088/1741-2552/aaaed7. Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC6576290, https://pubmed.ncbi.nlm.nih.gov/29589592/. **Verified.**
- **Evidence level:** E4. Within-subject comparison of MIMO-patterned against random stimulation, n = 8 stimulated.
- **Key numbers:**
  - 37% facilitation of short-term/working memory (DMS).
  - About 35% improvement in both short- and long-term retention, with long-term measured as delayed recognition at roughly 20–75 min.
  - Enrolment: 22 enrolled, 17 recorded, 8 stimulated. DMS was analysed in 7 patients and delayed recognition in 6.
  - About 50% of session-2 trials were stimulated (60% MIMO, 40% random).
- **Caveats:**
  - Only 8 stimulated patients, all with epilepsy.
  - The Discussion says "all 8 positive", but the Results show Px19 had no DMS effect.
  - The sphericity assumption was violated.
  - Long-term retention was measured only at minutes to about an hour, not days.
  - The two tasks used different image sets.
  - Press coverage says impaired patients benefited more. **The paper itself does not support this:** it says patients with documented memory deficits (Px14, Px15, Px21) were facilitated *about as much* as the others, and Px14 and Px15 were excluded from delayed-recognition testing because their baseline was too low.
- **Relevance to advanced AD:** Low in the near term. The approach needs (a) recordable CA3 and CA1 ensembles from which to fit the model, and (b) surviving CA1 neurons to stimulate. Both degrade heavily in advanced AD, where hippocampal neuron and synapse loss is severe (see §6.4 on SV2A). The prosthesis assists *encoding of new items*. It does not recover old memories.

### 1.2 Roeder et al. 2024 — content-specific stimulation with a memory decoding model (MDM)

- **Claim:** Stimulation patterns derived from a memory decoding model of CA3/CA1 firing, delivered to CA1 and CA3 during the sample phase, changed recognition memory in a way specific to image category and feature.
- **Citation:** Roeder BM, She X, Dakos AS, Moore B, Wicks RT, Witcher MR, Couture DE, Laxton AW, Clary HM, Popli G, Liu C, Lee B, Heck C, Nune G, Gong H, Shaw S, Marmarelis VZ, Berger TW, Deadwyler SA, Song D, Hampson RE. *Developing a hippocampal neural prosthetic to facilitate human memory encoding and recall of stimulus features and categories.* **Front Comput Neurosci** 2024;18:1263311. DOI 10.3389/fncom.2024.1263311. Note: the journal is *Computational*, not *Human*, Neuroscience. Seen: frontiersin.org text page; Wake Forest press release https://newsroom.wakehealth.edu/news-releases/2024/02/neural-prosthetic-device-can-help-humans-restore-memory. **Verified (abstract and press release).**
- **Evidence level:** E4. n = 14 epilepsy patients, per the press release.
- **Key numbers:**
  - Significant change in performance in **22.4%** of patient-by-category combinations.
  - With bilateral stimulation, "almost 40%" showed significant changes.
  - The authors say the most pronounced change was in people with impaired memory (press release statement).
- **Caveats:**
  - "Change" includes both directions. The abstract does not say that all significant changes were improvements.
  - The unit of analysis is patient × category, not patient.
  - The "impaired subjects benefited most" statement comes from the press release, not from a quantified result I could see.
- **Relevance to advanced AD:** The idea is conceptually attractive, because it would write category-specific memory codes. In practice it is far from use. The group states the long-term goal is AD, stroke and TBI. No AD patient has been tested.

### 1.3 Limits of the prosthesis paradigm (synthesis, not a single source)

- All human data come from temporary epilepsy-monitoring electrodes, with sessions lasting days. No chronic implant has been reported.
- Effects are measured over minutes to one hour.
- The model is fitted per patient from that patient's own hippocampal recordings. In advanced AD the input (CA3) and the output target (CA1) are themselves degenerated.
- Two earlier human studies conflict on whether direct hippocampal and entorhinal stimulation helps memory; see §2.3. This shows that stimulation pattern, target and timing matter a great deal.

---

## 2. Closed-loop and open-loop intracranial stimulation (DARPA Restoring Active Memory, RAM)

### 2.1 Ezzyat et al. 2018 — closed-loop lateral temporal cortex (LTC) stimulation

- **Claim:** A classifier detected moments of poor encoding. Stimulation of the lateral temporal cortex delivered at those moments increased later recall of the words studied then.
- **Citation:** Ezzyat Y, Wanda PA, Levy DF, Kadel A, Aka A, Pedisich I, Sperling MR, Sharan AD, Lega BC, Burks A, Gross RE, Inman CS, Jobst BC, Gorenstein MA, Davis KA, Worrell GA, Kucewicz MT, Stein JM, Gorniak R, Das SR, Rizzuto DS, Kahana MJ. *Closed-loop stimulation of temporal cortex rescues functional networks and improves memory.* **Nat Commun** 2018;9:365. DOI 10.1038/s41467-017-02753-0. Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC5802791. **Verified.**
- **Evidence level:** E4. n = 25 epilepsy patients, 29 targets (18 LTC, 11 other sites).
- **Key numbers:**
  - Lateral temporal stimulation raised the relative probability of recall by **15%** (P = 0.02).
  - Odds ratio for stimulated against matched unstimulated words was 1.18 (P = 0.04).
  - Stimulation at other sites gave OR 0.87 (not significant).
- **Caveats:**
  - Effects are modest and only borderline significant.
  - The LTC and non-LTC groups were different patients, not randomised.
  - High-frequency activity did not change. The evidence for mechanism rests on the classifier output.
  - Two authors disclosed that they were forming a company (Nia Therapeutics).
  - The authors themselves conclude that open-loop hippocampal and MTL stimulation "is unlikely to reliably improve memory".
- **Relevance to advanced AD:** Indirect, but a real point in our favour. The target is *neocortex*, which in AD is affected later than the MTL, and the method compensates for *bad encoding states*. Both features fit a damaged system better than a prosthesis that depends on the hippocampus does. There are no AD data.

### 2.2 Ezzyat et al. 2023 (Cerebral Cortex) — larger closed-loop sample

- **Claim:** Closed-loop LTC stimulation improved list recall. How well it worked depended on the target's functional and anatomical connectivity, specifically its proximity to white matter.
- **Citation:** Ezzyat Y, Kragel JE, Solomon EA, Lega BC, Aronson JP, Jobst BC, Gross RE, Sperling MR, Worrell GA, Sheth SA, Wanda PA, Rizzuto DS, Kahana MJ. *Functional and anatomical connectivity predict brain stimulation's mnemonic effects.* **Cereb Cortex** 2024;34(1) (online 1 Dec 2023). DOI 10.1093/cercor/bhad427. Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC10793570. **Verified.**
- **Evidence level:** E4. n = 47 patients and 57 targets. 34 patients received closed-loop stimulation and 13 received stimulation at random times.
- **Key numbers:**
  - Closed-loop stimulation: **+10.4% ± 4.2** recall on stimulated lists (P = 0.01).
  - Random-timing stimulation: −3.4% (P = 0.60).
  - The difference between closed-loop and random was only a trend (P = 0.08).
- **Caveats:**
  - The random group arose from a technical labelling error, so it was an unplanned natural experiment rather than a designed control.
  - Comparisons are between subjects.
  - Most patients received 200 Hz stimulation, but frequencies were mixed.
  - Only verbal memory was tested.
- **Relevance to advanced AD:** Supports two design rules. (i) *State-dependent timing* matters. (ii) *Targeting white matter* or hubs works better than targeting grey matter. Both carry over to any future AD device.

### 2.3 Entorhinal and hippocampal stimulation: conflicting results

| Study | Result | Status |
|---|---|---|
| Suthana N, Haneef Z, Stern J, et al., Fried I. *Memory enhancement and deep-brain stimulation of the entorhinal area.* **N Engl J Med** 2012;366:502–510. PubMed 22316444, https://pmc.ncbi.nlm.nih.gov/articles/PMC3447081 | n = 7 epilepsy patients. Entorhinal stimulation during learning improved later spatial memory in a virtual town. Direct hippocampal stimulation did not help. Stimulation reset theta phase. | Verified (abstract-level) |
| Jacobs J, Miller J, Lee SA, et al., Kahana MJ. *Direct electrical stimulation of the human entorhinal region and hippocampus impairs memory.* **Neuron** 2016;92:983–990. PubMed 27930911 | 50 Hz stimulation during encoding **impaired** spatial and verbal memory. Larger multicentre sample. | Verified (abstract-level) |
| Titiz AS, Hill MRH, Mankin EA, et al., Fried I, Suthana N. *Theta-burst microstimulation in the human entorhinal area improves memory specificity.* **eLife** 2017;6:e29515. https://elifesciences.org/articles/29515 | n = 13. Theta-burst microstimulation of right entorhinal **white matter** (angular bundle / perforant path) improved recognition of people and rejection of similar lures. Grey-matter sites did not help. | Verified |
| Mankin EA, Aghajan ZM, Schuette P, et al. **Brain Stimul** 2021 (2020 online) | Stimulation of right entorhinal white matter during learning helped visual memory encoding. | Partly verified (search snippet only) |

**Synthesis:** The memory effect depends on target (white against grey matter), pattern (theta-burst against 50 Hz) and timing. This is the best explanation of why open-loop MTL stimulation is unreliable, and it bears directly on fornix and entorhinal DBS designs in AD.

---

## 3. Non-invasive deep and network stimulation

### 3.1 Transcranial temporal interference (TI) to the hippocampus — Violante et al. 2023

- **Claim:** Two kHz-range current pairs with a small frequency difference create an envelope that peaks in the hippocampus, sparing the overlying cortex. In healthy volunteers this modulated hippocampal fMRI activity and improved the accuracy of episodic memory.
- **Citation:** Violante IR, Alania K, Cassarà AM, Neufeld E, Acerbo E, Carron R, Williamson A, Kurtin DL, Rhodes E, Hampshire A, Kuster N, Boyden ES, Pascual-Leone A, Grossman N. *Non-invasive temporal interference electrical stimulation of the human hippocampus.* **Nat Neurosci** 2023;26:1994–2004. DOI 10.1038/s41593-023-01456-8. A publisher correction was issued for one affiliation. Seen: abstract and record pages; I could not open the full text. **Verified (abstract).** The author list is from memory and is UNVERIFIED beyond Violante and Grossman.
- **Evidence level:** E4/E5. Cadaver field measurements plus healthy-volunteer fMRI and behavioural experiments.
- **Key numbers:** UNVERIFIED. I could not access the effect size, the sample size or the theta-frequency envelope parameters.
- **Caveats:** Healthy young volunteers only. The size of the behavioural effect is unclear. The degree of focality in atrophied brains, where enlarged CSF spaces alter current paths, is untested.
- **Relevance to advanced AD:** Potentially important as a **non-surgical** way to reach the hippocampus. This matters for frail patients with advanced disease who cannot undergo DBS. Whether there is enough hippocampal tissue left to respond is the open question.

### 3.2 Reinhart & Nguyen 2019 — theta-gamma HD-tACS restores working memory in older adults

- **Claim:** 25 min of high-definition tACS tuned to the individual, and designed to resynchronise frontotemporal theta and temporal theta-gamma coupling, brought older adults' working memory up to the level of younger adults for at least 50 min after stimulation.
- **Citation:** Reinhart RMG, Nguyen JA. *Working memory revived in older adults by synchronizing rhythmic brain circuits.* **Nat Neurosci** 2019;22:820–827. DOI 10.1038/s41593-019-0371-x. Seen: PMC6486414 record; NEJM Journal Watch summary. **Verified (abstract-level).**
- **Evidence level:** E2. Sham-controlled. Participants were aged 60–76 and cognitively normal.
- **Key numbers:** Effect lasted more than 50 min after stimulation. Theta band 4–8 Hz, gamma above 25 Hz.
- **Caveats:**
  - Effects lasted under one hour.
  - Healthy older adults only.
  - Replication of tACS memory effects across labs is mixed (general literature, not checked here).
- **Relevance to advanced AD:** Low on its own.

### 3.3 Grover et al. 2022 — 4-day repetitive HD-tACS with 1-month persistence

- **Claim:** Four consecutive days of 20-min HD-tACS improved word-list memory in older adults, and the benefit persisted at one month. Gamma stimulation (60 Hz) over the dorsolateral prefrontal cortex (DLPFC) improved long-term memory (primacy). Theta stimulation (4 Hz) over the inferior parietal lobule (IPL) improved working memory (recency).
- **Citation:** Grover S, Wen W, Viswanathan V, Gill CT, Reinhart RMG. *Long-lasting, dissociable improvements in working memory and long-term memory in older adults with repetitive neuromodulation.* **Nat Neurosci** 2022;25(9):1237–1246. DOI 10.1038/s41593-022-01132-3. Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC10068908. **Verified.**
- **Evidence level:** E1/E2. Randomised, double-blind, sham-controlled. 156 enrolled and 150 analysed across three experiments (60 + 60 + 30). Ages 65–88.
- **Key numbers:**
  - Cohen's d at one month: 0.75 for gamma → primacy, 0.98 for theta → recency.
  - Press reports translate this to about 3–4 more words recalled against sham.
  - **Lower baseline MoCA predicted larger and more durable gains.** Correlations of baseline MoCA with gains were r ≈ −0.80 to −0.82 during stimulation, and r = −0.795 (DLPFC gamma) and r = −0.499 (IPL theta) at follow-up.
  - Rate of improvement during the four days predicted the one-month benefit (r = 0.82 for primacy).
- **Caveats:**
  - Groups were small, about 15–20 per arm.
  - The MoCA analyses were not corrected for multiple comparisons.
  - Only one follow-up time point.
  - Auditory-verbal free recall only.
  - Participants were not demented. Enrolment figures differ between press reports (STAT said 120, NIH said 150).
- **Relevance to advanced AD:** **A point in our favour.** This is one of the few rigorous datasets showing that *more impaired* brains gain more, with a durable effect after a short course. The counterweight is that participants were healthy older adults, so "impaired" here means a low-normal MoCA, not dementia. Extrapolating to MMSE < 15 is unsupported.

### 3.4 40 Hz gamma sensory stimulation (Cognito Therapeutics Spectris; HOPE pivotal trial)

- **Claim:** At-home 40 Hz light-and-sound stimulation for 12 months **did not separate from sham** on the primary endpoint in mild-to-moderate AD. A prespecified mild-stage subgroup showed nominal benefits.
- **Citation:** Results presented at CTAD and announced 16–17 Nov 2026. Seen: Alzheimer's Drug Discovery Foundation announcement https://www.alzdiscovery.org/news-room/announcements/cognito-reports-pivotal-phase-3-results-for-spectris-ad-a-non-invasive-at-home-approach-for-alzheimers-treatment-backed-by-addf-investment ; NeurologyLive https://www.neurologylive.com/view/spectris-misses-primary-end-point-pivotal-hope-trial-alzheimer-disease ; Fierce Biotech (headline seen). **Verified that the primary endpoint was missed.** There is no peer-reviewed paper yet.
- **Evidence level:** E1. Pivotal RCT, n = 673 per secondary coverage.
- **Key numbers (secondary coverage, UNVERIFIED in primary form):** The mild subgroup (n ≈ 395) showed a 64% relative effect on CDR-SB (p = 0.005), 73% on iADRS (p = 0.017) and 69% on MMSE (p = 0.123). These were not adjusted for multiplicity. Tolerability was good.
- **Caveats:** Primary failure. The subgroup is exploratory.
- **Relevance to advanced AD:** **Strong counter-evidence.** The only signal points to *mild* disease. The moderate-stage participants apparently did not benefit, and ADDF frames this as "earlier intervention may be key".

### 3.5 Precuneus rTMS in AD — UNVERIFIED

- Koch G, et al. *Precuneus magnetic stimulation for Alzheimer's disease: a randomized, sham-controlled trial.* **Brain** 2022. From memory: about 50 patients with mild-to-moderate AD and 24 weeks of rTMS, with CDR-SB stable on active treatment against worsening on sham. **UNVERIFIED.** The search budget ran out before I could check this. Verify before citing.

---

## 4. Deep brain stimulation in AD

### 4.1 Fornix DBS — the ADvance trial (phase II)

- **Claim:** Bilateral fornix DBS was safe in mild AD. At 12 months it did not separate from sham on ADAS-Cog-13 or CDR. A post-hoc analysis found that patients aged 65 or over trended towards benefit and those under 65 towards harm.
- **Citation:** Lozano AM, Fosdick L, Chakravarty MM, Leoutsakos JM, Munro C, Oh E, Drake KE, Lyman CH, Rosenberg PB, Anderson WS, Tang-Wai DF, Pendergrass JC, Salloway S, Asaad WF, Ponce FA, Burke A, Sabbagh M, Wolk DA, Baltuch G, Okun MS, Foote KD, McAndrews MP, Giacobbe P, Targum SD, Lyketsos CG, Smith GS. *A phase II study of fornix deep brain stimulation in mild Alzheimer's disease.* **J Alzheimers Dis** 2016;54(2):777–787. NCT01608061. Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC5026133. **Verified (abstract/major results).** The full author list is from memory.
- **Evidence level:** E1. Randomised, double-blind, sham-controlled, n = 42. Powered for safety, not efficacy.
- **Key numbers:**
  - No separation on ADAS-Cog-13 or CDR at 12 months.
  - Glucose metabolism (FDG-PET) rose at 6 months; this was not significant at 12 months.
  - By age: under 65, n = 12; 65 or over, n = 30.
  - Targum et al. reported effect sizes of +0.2 for under 65 (favouring sham) and −0.52 for 65 or over (favouring active). Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC8461716.
  - The two-year follow-up reported a favourable safety profile (PMC6518401).
- **Caveats:**
  - The age effect is post hoc. A commentary in the same journal called the benefit "quite modest".
  - Younger patients may decline *faster* with stimulation, which is a real safety signal.
- **Germann et al. 2025:** In fornix-DBS patients, two thirds had unchanged or larger hippocampal volumes at 12 months. *Biomarker changes associated with fornix deep brain stimulation in Alzheimer's disease.* **Alzheimers Dement** 2025. DOI 10.1002/alz.70394. https://pmc.ncbi.nlm.nih.gov/articles/PMC12198481/. **Verified (search snippet).** This is uncontrolled for the comparison that matters.

### 4.2 ADvance II (NCT03622905)

- Pivotal, 12-month, double-blind, randomised trial in mild AD. Target enrolment was 74, according to the UT Austin site. Primary endpoint: change in iADRS.
- ClinicalTrials.gov lists the trial as **completed, with primary completion in February 2024**: https://clinicaltrials.gov/study/NCT03622905.
- **As of December 2026 I found no published results and no sponsor press release.** That results have not been published nearly three years after primary completion is itself weak counter-evidence (publication bias), but it should not be read as a negative result. **Status of results: UNVERIFIED / not found.**

### 4.3 Fornix DBS meta-analysis (preprint, 2025)

- **Claim:** Across 10 studies, the pooled cognitive effect of fornix DBS is null: ADAS-Cog SMD 0.05 with a confidence interval spanning zero, and MMSE SMD about 0. Some studies in *severe* AD showed early, transient MMSE and MoCA gains. Mild-AD RCTs showed no clinically meaningful benefit.
- **Citation:** Fahim F, Farajzadeh M, Rahatijafarabad B, et al., Zali A. *Deep brain stimulation of the fornix for Alzheimer's disease: a systematic review and meta-analysis of cognitive and motor outcomes.* **medRxiv** 2025. DOI 10.64898/2025.11.30.25341330. Seen: https://www.medrxiv.org/content/10.64898/2025.11.30.25341330v1. **Verified (preprint; not peer reviewed).**
- **Relevance to advanced AD:** **Mixed, but contains an "in our favour" detail.** Older and more advanced patients may show *transient* gains, while mild AD does not benefit. These severe-AD studies are uncontrolled and small. A 2026 peer-reviewed meta-analysis of DBS in AD (BMC Neurology, DOI 10.1186/s12883-026-05363-w, seen as a title only) notes that ADvance is the *only* randomised, sham-controlled DBS study in AD.

### 4.4 Nucleus basalis of Meynert (NBM) DBS

- **Kuhn J, Hardenacke K, Lenartz D, et al., Sturm V. *Deep brain stimulation of the nucleus basalis of Meynert in Alzheimer's dementia.* Mol Psychiatry 2015;20:353–361.**
  - Design: n = 6, mild-to-moderate AD; a 4-week double-blind sham phase, then 11 months open-label.
  - Result: 4 of 6 were "responders" (stable or improved ADAS-Cog) at 12 months. No serious stimulation-related adverse events.
  - **Verified (search-level).**
  - Evidence: E3. Interpreted as feasibility, not efficacy (Alzforum).
- **Jiang Y, et al. *Deep brain stimulation of the nucleus basalis of Meynert modulates hippocampal–frontoparietal networks in patients with advanced Alzheimer's disease.* Transl Neurodegener 2022;11:51.** DOI 10.1186/s40035-022-00327-9. Chinese registry ChiCTR1900022324.
  - **This is directly about advanced AD:** inclusion was MMSE 2–16, moderate-to-severe.
  - Design: n = 8 bilateral NBM-DBS (means reported for n = 6), followed for 12 months.
  - Result: MMSE improved at 1 month (P < 0.05, paired t-test). The authors' summary describes "short-term cognitive improvement" linked to changes in hippocampus-centred network connectivity.
  - The search summary indicates that cognition did not differ from baseline at 12 months. **I could not open the full text to confirm this, so the 12-month finding is UNVERIFIED.** The title is from memory and UNVERIFIED. The core facts (n = 8, MMSE 2–16, short-term gain) are verified from snippets.
  - Evidence: E3. Uncontrolled.
  - **Relevance:** **The most direct "in our favour" stimulation datum for advanced AD.** Surgery was feasible at MMSE 2–16, and the first month showed a measurable cognitive change. **Counter:** the series is tiny and unblinded, the gain was transient, and a placebo or post-operative effect is plausible.

---

## 5. Sleep-based memory enhancement

### 5.1 Ngo et al. 2013 — closed-loop auditory stimulation of slow oscillations

- **Claim:** Pink-noise clicks timed to slow-oscillation up-states enhanced the slow-oscillation rhythm, phase-coupled spindles and overnight retention of word pairs. Out-of-phase stimulation was ineffective.
- **Citation:** Ngo HVV, Martinetz T, Born J, Mölle M. *Auditory closed-loop stimulation of the sleep slow oscillation enhances memory.* **Neuron** 2013;78(3):545–553. DOI 10.1016/j.neuron.2013.03.006. PDF seen: https://www.inb.uni-luebeck.de/fileadmin/files/PUBPDFS/NgMaBoMo13.pdf. **Verified (abstract).** The DOI is from memory.
- **Evidence level:** E2. Healthy young adults.
- **Counter-evidence:** Several replications strengthened slow oscillations and spindles **without a memory benefit**. Examples: *Closed-loop acoustic stimulation enhances sleep oscillations but not memory performance*, eNeuro 2019, https://pmc.ncbi.nlm.nih.gov/articles/PMC6831893/; and *No benefit of auditory closed-loop stimulation on memory for semantically-incongruent associations*, 2021, PubMed 34182134.

### 5.2 Amnestic MCI — Papalambros et al. 2019

- **Claim:** In amnestic MCI, one night of acoustic stimulation raised slow-wave activity (SWA) by more than 10% over sham. Memory recall improved in only 5 of 9 patients.
- **Citation:** Papalambros NA, Weintraub S, Chen T, Grimaldi D, Santostasi G, Paller KA, Zee PC, Malkani RG. *Acoustic enhancement of sleep slow oscillations in mild cognitive impairment.* **Ann Clin Transl Neurol** 2019;6(7):1191–1201. https://pmc.ncbi.nlm.nih.gov/articles/PMC6649400. **Verified (abstract-level).** The author list is partly from memory.
- **Evidence level:** E2. Randomised crossover, n = 9.
- **Caveat:** No reliable memory effect. The authors suggest a larger or longer enhancement may be needed.

### 5.3 AD patients — at-home acoustic stimulation (Van den Bulcke et al.)

- **2023 pilot:** J Clin Sleep Med 2023. n = 11, mild-to-moderate AD, 14 nights at home with a DREEM headband delivering phase-locked 40 dB pink noise. Stimulation was feasible and significantly increased slow-wave sleep (SWS). PubMed 37593850. **Verified (abstract-level).**
- **2025 study:** Am J Geriatr Psychiatry 2025. n = 15 AD, mean age 76. Two weeks at home, open-label, with nights randomly assigned to stimulation or sham. SWA and SWS were enhanced consistently. **Verified (search snippets).**
- **Evidence level:** E3.
- **Caveat:** These studies show that sleep can be modulated in AD. **No memory benefit has been shown in AD.**
- **Ongoing:** NCT07529015, a sham-controlled phase-locked acoustic stimulation trial in AD, amnestic MCI and controls, with memory and **plasma p-tau217** outcomes. Status not checked.
- **Mouse data:** In 3xTgAD mice, acoustic stimulation improved memory and reversed the contribution of sleep deprivation to pathology (PMC9688064, title seen).
- **Relevance to advanced AD:** Sleep architecture degrades severely in advanced AD, with fewer slow oscillations and spindles to phase-lock to. Closed-loop stimulation can still increase SWS in mild-to-moderate AD, which counts in our favour. Even so, the memory link is unproven even in healthy people. The more plausible advanced-stage benefit is glymphatic or pathological rather than mnemonic, and that remains speculative.

### 5.4 Targeted memory reactivation (TMR)

- **I found no published sleep-TMR study in MCI or AD.** Sleep-TMR benefits appear to decline with normal ageing.
- **Closest datum:** Fernández RS, et al. *Improvement of episodic memory retention by a memory reactivation intervention across the lifespan: from younger adults to amnesic patients.* **Transl Psychiatry** 2022. DOI 10.1038/s41398-022-01915-z.
  - n = 150, including amnestic MCI patients.
  - Reactivation 24 h after face-name learning strengthened retention "irrespective of age and cognitive status".
  - **Verified (abstract/snippet).** Whether reactivation happened awake or during sleep is unconfirmed (probably awake, reconsolidation-based). Effect sizes are UNVERIFIED.
  - **In our favour:** Reconsolidation-based strengthening worked in amnestic patients.

---

## 6. Reading information out: connectomics and in-vivo synaptic imaging

### 6.1 H01 human cortex petavoxel — Shapson-Coe et al. 2024

- **Claim:** A 1 mm³ sample of human temporal cortex was reconstructed at nanoscale resolution by electron microscopy (EM).
- **Citation:** Shapson-Coe A, Januszewski M, Berger DR, et al., Jain V, Lichtman JW. *A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution.* **Science** 2024;384(6696):eadk4858. DOI 10.1126/science.adk4858. Seen: https://research.google/pubs/a-connectomic-study-of-a-petascale-fragment-of-human-cerebral-cortex/ and https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/. **Verified.**
- **Evidence level:** E5.
- **Key numbers:**
  - 1.4 PB of EM data.
  - About 57,000 cells: roughly 16,000 neurons, 32,000 glia and 8,000 vascular cells.
  - About 150 million synapses and about 230 mm of blood vessels.
  - Glia outnumber neurons 2:1.
- **Caveats:**
  - The tissue came from epilepsy surgery.
  - It took about a decade and the data are still only partly proofread.
  - 1 mm³ is about 10⁻⁶ of a human brain, which would mean roughly an exabyte-to-zettabyte scale for a whole brain (rough extrapolation, mine).
  - The method needs fixed, dead tissue.
- **Relevance to advanced AD:** Nil therapeutically. Conceptually it shows that **synapse-level structure can be captured**. Whether memory *content* is in that structure, and decodable, is unproven.

### 6.2 MICrONS 2025 — functional connectomics of mouse visual cortex

- **Claim:** In the same cubic millimetre of mouse visual cortex, researchers recorded calcium activity from about 76,000 excitatory neurons and then reconstructed the tissue by EM. This links function to wiring.
- **Citation:** The MICrONS Consortium. *Functional connectomics spanning multiple areas of mouse visual cortex.* **Nature** 2025;640:435–447. DOI 10.1038/s41586-025-08790-w. Seen: https://par.nsf.gov/biblio/10623788 and the NIH release (title only). **Verified.**
- **Evidence level:** E5.
- **Key numbers:**
  - Volume 1.3 × 0.87 × 0.82 mm³.
  - More than 200,000 cells, about 4 km of axons and about 523–524 million synapses.
  - 1.6 PB of data (Allen Institute and NIH releases).
  - 75,909 functionally imaged excitatory neurons.
  - Published as a package of 8–10 papers.
- **Relevance:** This is the first large demonstration that functional properties can partly be predicted from wiring. It is a necessary precondition for "reading" stored information. The data concern visual tuning, not episodic memory.

### 6.3 Can memory content be read from static structure?

- **Uytiepo M, et al., Maximov A. *Synaptic architecture of a memory engram in the mouse hippocampus.* Science 2025.** PubMed 40112060.
  - Engram neurons did **not** preferentially wire to each other.
  - Learning produced input-specific, spatially restricted *upscaling* of individual synapses, changes in organelles and astrocytes, and multi-synaptic boutons contacting up to six dendrites.
  - **Verified (search snippet / PubMed title).** Details beyond these are UNVERIFIED.
  - **Implication:** Memory traces are distributed, subtle changes in synaptic weight and ultrastructure, not obvious wiring motifs. This makes static read-out harder.
- **Memory Decoding Challenge** (Aspirational Neuroscience / Carboncopies): a $100,000 prize for the first decoding of a non-trivial learned memory from a static connectome. **Unclaimed as of 2025–2026** (The Transmitter, https://www.thetransmitter.org/brain-inspired/can-neuroscientists-decode-memories-solely-from-a-map-of-synaptic-connections/). **Verified (secondary).**
- **Light-microscopy connectomics (LICONN):** Tavakoli MR, et al., Danzl JG. *Light-microscopy-based connectomic reconstruction of mammalian brain tissue.* **Nature** 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12158774. About 16× hydrogel expansion with pan-protein staining on a standard spinning-disk confocal, at roughly 20 nm lateral and 50 nm axial effective resolution, in mouse cortex. It also gives molecular information at synapses. **Verified.** I found no human-tissue application.
- **Relevance to advanced AD:** All of these are ex-vivo and destructive. They give **no route to reading information from a living patient**. Their value to the roadmap is (a) post-mortem study of *what remains* in AD tissue, and (b) a long-horizon argument about information preservation. **Counter:** reading content has not been achieved even in mouse, and in AD the synapses carrying the information are themselves being lost.

### 6.4 In-vivo synaptic density: SV2A PET ([¹¹C]UCB-J)

- **Chen MK, Mecca AP, Naganawa M, et al., van Dyck CH, Carson RE. *Assessing synaptic density in Alzheimer disease with synaptic vesicle glycoprotein 2A positron emission tomographic imaging.* JAMA Neurol 2018;75(10):1215–1224.** DOI 10.1001/jamaneurol.2018.1836. Seen: https://pmc.ncbi.nlm.nih.gov/articles/PMC6233853. **Verified for the 41% figure. The DOI and page numbers are from memory.**
  - **41% lower hippocampal SV2A binding** (BP_ND) in MCI-to-early AD (n = 10) against cognitively normal people (n = 11).
- **Mecca AP, et al. 2020** (Alzheimers Dement): widespread synaptic loss beyond the hippocampus (PMC7383876, title-level). **Verified (title).**
- 2024 follow-up: APOE ε4/ε4 carriers have lower hippocampal synaptic density than ε3/ε3. **Verified (snippet).**
- **Relevance to advanced AD:** This is the best available **in-vivo gauge of the remaining substrate**. It is useful for (a) selecting patients for stimulation or prosthesis, and (b) a closed-loop or digital-twin dosing variable. **Counter:** a 41% hippocampal loss *already at the MCI-to-mild stage* implies much more extensive loss in advanced AD. SV2A also measures synapse *number*, not information content. **I have no verified advanced-stage SV2A data** (UNVERIFIED gap).
- **7T MRI:** It resolves hippocampal subfields (CA1, dentate gyrus) in vivo at roughly 0.5 mm. That is still about 1,000× too coarse for individual synapses. This is general knowledge, not checked against a specific source this session; UNVERIFIED.

---

## 7. Brain–computer interfaces (state of the art, 2023–2026)

| System / study | What it shows | Bandwidth | Status |
|---|---|---|---|
| Willett FR, Kunz EM, Fan C, et al., Henderson JM. *A high-performance speech neuroprosthesis.* **Nature** 2023;620:1031–1036. DOI 10.1038/s41586-023-06377-x | Intracortical Utah arrays decode attempted speech in ALS. | **62 words/min**, about 3.4× the previous record; natural speech is about 160 wpm. 9.1% WER on 50 words, 23.8% on 125k words (WER figures from memory, UNVERIFIED). | Verified (62 wpm). Lead author calls it a proof of concept. |
| Card NS, Wairagkar M, Iacobacci C, et al., Brandman DM, Stavisky SD. *An accurate and rapidly calibrating speech neuroprosthesis.* **N Engl J Med** 2024;391:609–618. DOI 10.1056/NEJMoa2314132 | One ALS participant, four arrays in ventral precentral gyrus. | **97.5% accuracy**, 125k-word vocabulary. 90.2% after about 1.4 h of extra training. Stable more than 8 months. About 32 wpm in conversation (from memory; preprint gives 6.8 correct wpm to expert listeners for natural speech). | Verified (97.5%, 90.2%). Single participant. |
| Neuralink (PRIME) | Cursor control. 4.6 bits/s (first participant, 2024). Company reports 11.32 bits/s and a median of about 10 bits/s across participants (Oct 2025/2026, pretrained decoders). About 21 implanted by early 2026 (secondary). | about 10 bits/s | Company-reported. **Not peer reviewed.** |
| Synchron (Stentrode, COMMAND feasibility) | Endovascular, no craniotomy. 6 US patients. Primary safety endpoint met. | Low; switch-like control (not verified this session) | Pivotal trial planned. Not FDA approved. |
| Precision Neuroscience (Layer 7) | FDA 510(k) clearance in April 2025 for a thin-film cortical array implanted up to 30 days. | High channel count; mapping only | Not a chronic BCI. |

- **Relevance to memory and advanced AD:** All current BCIs **decode output from motor or speech cortex**, which is intact in ALS. **None reads or writes episodic memory.** Their bandwidth is about 10 bits/s, compared with the vast state space of a declarative memory.
- Two pieces do transfer to AD:
  - **(a) Chronic, high-channel, stable recording hardware.** This is what a hippocampal prosthesis would need beyond epilepsy-monitoring electrodes.
  - **(b) Pretrained "foundation" neural decoders** that need little recalibration. This matters when a degenerating brain makes the neural code drift.
- **Counter:**
  - BCIs work because motor intention is *generated intact* and only the output pathway is broken. In AD the generator itself (encoding and storage) is failing.
  - A patient with advanced AD cannot actively train a decoder.
  - The surgical risk-benefit balance differs from ALS.
- **UNVERIFIED (not checked; budget exhausted):** Wairagkar et al. 2025 Nature (instantaneous voice synthesis); Littlejohn et al. 2025 Nat Neurosci (streaming speech).

---

## 8. Behavioural relearning and external memory

### 8.1 Goal-oriented cognitive rehabilitation — GREAT trial

- **Claim:** Ten weekly sessions of individual, goal-oriented cognitive rehabilitation (CR), plus 4 maintenance sessions, greatly improved attainment of personal everyday goals in mild-to-moderate dementia. The effect held at 9 months.
- **Citation:** Clare L, Kudlicka A, Oyebode JR, et al., Woods RT. *Individual goal-oriented cognitive rehabilitation to improve everyday functioning for people with early-stage dementia: a multicentre randomised controlled trial (the GREAT trial).* **Int J Geriatr Psychiatry** 2019;34:709–721. DOI 10.1002/gps.5076. Also NIHR HTA 2019;23(10). Seen: https://orca.cardiff.ac.uk/119406, PMC6593854/PMC6441850. **Verified.**
- **Evidence level:** E1. Single-blind RCT, n = 475 randomised, 426 analysed.
- **Key numbers:**
  - Goal attainment rated by participants: d = 0.97 at 3 months and 0.94 at 9 months.
  - Rated by informants: d = 1.11 and 0.96.
- **Caveats:**
  - **No effect on secondary outcomes** (cognition, mood, quality of life).
  - The two reports disagree on cost-effectiveness: the journal paper found none, the HTA monograph found it cost-effective at some thresholds.
  - Participants were "early-stage" (MMSE ≥ 18 per protocol; from memory, UNVERIFIED).
- **Relevance to advanced AD:** **In our favour, with limits.** A large effect on *functional* goals, achieved without restoring memory, shows that "rescue" can be defined as function. The population was not advanced.

### 8.2 Errorless learning and spaced retrieval

- **Haslam C, et al. 2011, Neuropsychol Rehabil** (PubMed 21229436): both methods beat trial-and-error learning for name recall, and spaced retrieval outperformed errorless learning in mild-to-moderate impairment. **Verified (snippet).**
- A 2013 meta-analysis of spaced retrieval training for semantic memory in AD and related disorders (J Speech Lang Hear Res, DOI 10.1044/1092-4388(2013/12-0352)). Seen as title/abstract; effect sizes UNVERIFIED.
- **Hopper T, et al. 2005** (ASHA evidence review): suitable candidates have declarative memory impairment "ranging from **mild to severe**", provided they can take part in structured training. **Verified (snippet).**
- **Folkerts AK, et al. 2017** (systematic review, long-term care residents): only 2 studies could be meta-analysed, SMD = 1.16 for global cognition. No effects on other outcomes. **Verified (snippet).** Very thin.
- **Mechanistic rationale:** These methods rely on **implicit and procedural memory**, which is relatively spared until late (basal ganglia and cerebellum). Clare L, Wilson BA, Breen K, Hodges JR. *Errorless learning of face-name associations in early Alzheimer's disease.* Neurocase 1999. Reference seen in Woodberry's bibliography; verified as a citation only.
- **Evidence level:** E2/E3, many single-case designs.
- **Relevance to advanced AD:** **One of the few approaches with any data down to the severe range.** This is a genuine "in our favour" point. It teaches specific *new*, functionally useful associations such as names, a pill routine or the use of a memory aid. **Counter:** gains are item-specific, generalise poorly and need continued practice. There is no severity-stratified meta-analysis for moderate-to-severe dementia (verified gap).

### 8.3 Reminiscence therapy — Cochrane 2018

- **Citation:** Woods B, O'Philbin L, Farrell EM, Spector AE, Orrell M. *Reminiscence therapy for dementia.* **Cochrane Database Syst Rev** 2018;3:CD001120. DOI 10.1002/14651858.CD001120.pub3. PubMed 29493789. **Verified.**
- **Evidence level:** E1 (Cochrane review). 22 RCTs with 1,972 participants; 16 studies (n = 1,749) in the meta-analyses.
- **Key numbers:**
  - Cognition SMD 0.11 (95% CI 0.00–0.23), from high-quality evidence. The effect was **not maintained** at follow-up.
  - Small, setting-dependent effects on quality of life and communication.
  - No clear effect on mood, function or agitation.
  - In two large joint-reminiscence studies, carers became slightly more anxious.
  - No harms to people with dementia.
- **Relevance to advanced AD:** It draws on remote autobiographical memory, which is relatively preserved under the temporal gradient (Ribot). This makes it appropriate for later stages. The benefit, however, is **small and transient**.

### 8.4 Wearable-camera lifelogging (SenseCam)

- **Berry E, Kapur N, Williams L, Hodges S, Watson P, Smyth G, Srinivasan J, Smith R, Wilson B, Wood K. *The use of a wearable camera, SenseCam, as a pictorial diary to improve autobiographical memory in a patient with limbic encephalitis.* Neuropsychol Rehabil 2007;17(4/5):582–601.**
  - Verified as a full citation in Woodberry's reference list. That list prints the pages as "582-681", probably a typo; check. The DOI was not seen.
  - Single case. Reviewing SenseCam images improved and maintained recall of events, against a written diary.
  - A follow-up fMRI case study is Berry et al. 2009 JNNP.
- **Woodberry E, Browne G, Hodges S, Watson P, Kapur N, Woodberry K. *The use of a wearable camera improves autobiographical memory in patients with Alzheimer's disease.* Memory 2015;23(3):340–349.**
  - Author manuscript read in full: https://www.microsoft.com/en-us/research/wp-content/uploads/2018/02/Woodberry-et-al-Memory.pdf. **Verified (content).** Volume and pages are from memory; DOI 10.1080/09658211.2014.886703 is UNVERIFIED.
  - **Design:** n = 6, mild-to-moderate AD. Events were reviewed every two days over two weeks. 40 events in total, each patient serving as their own control against a written diary.
  - **Results:**
    - SenseCam review produced significantly more recalled details than the diary in **5 of 6 patients** over two weeks.
    - At **3 months**, 4 of 5 patients (one dropped out) still recalled significantly more in the SenseCam condition.
    - For one patient, recall at 3 months was **more than triple** that in the diary condition.
    - Patients disliked the diary. Spouses managed the technology without difficulty.
  - The authors conclude it "may significantly improve autobiographical memory in patients with even **moderate** AD".
  - **Evidence level:** E3. Multiple single-case design, not blinded.
  - **Caveats:** Very small n. Spouse-assisted. Recall was tested on the reviewed events, so it shows rehearsal of a specific event, not general memory improvement. Not randomised.
- **Relevance to advanced AD — a strong "in our favour" detail:** Rich, first-person, *visual* cues triggered **recollection, not just knowing**. Browne et al. found that self-report indicated autobiographical recollection with SenseCam but not with a diary. **This suggests part of the moderate-AD deficit is in access, not storage.** Modern hardware such as phones, smart glasses and AI-curated summaries can make this far cheaper. **Counter:** the benefit is limited to reviewed events. It depends on a caregiver. It has not been tested beyond moderate AD.

### 8.5 Digital memory aids (general)

- Not systematically searched this session; **UNVERIFIED** gap. The evidence base for reminders, smart-home prompts and conversational agents in moderate-to-severe AD consists largely of small feasibility studies. Fill this gap in a later pass.

---

## 9. Digital twins / The Virtual Brain (TVB) and closed-loop dosing

- **Stefanovski L, Triebkorn P, Spiegler A, et al., Ritter P. *Linking molecular pathways and large-scale computational modeling to assess candidate disease mechanisms and pharmacodynamics in Alzheimer's disease.* Front Comput Neurosci 2019;13:54.** In this model, individual Aβ burden modulates regional excitation/inhibition balance, giving local hyperexcitation, and virtual AD brains show slower simulated EEG. The authors model the effect of memantine in silico (from memory, UNVERIFIED). **Verified (snippet).**
- **Monteverdi A, Palesi F, et al., Jirsa V, Ritter P, D'Angelo E, Gandini Wheeler-Kingshott CAM. *Virtual brain simulations reveal network-specific parameters in neurodegenerative dementias.* Front Aging Neurosci 2023;15:1204134.** TVB models built from MRI distinguish AD from FTD by their parameter patterns. **Verified (title/snippet).** The full author list is from memory.
- **Yalçınkaya BH, Petkoski S, Jirsa V, et al. *Personalized virtual brains of Alzheimer's disease link dynamical biomarkers of fMRI with increased local excitability.* medRxiv 2023.** Preprint. **Verified (title).**
- **EBRAINS-reported study, Alzheimers Dement 2024:** personalised models built from EEG predicted progression from MCI to AD and outperformed standard EEG biomarkers. **Exact title and authors UNVERIFIED.**
- **Evidence level:** E6.
- **Relevance to advanced AD:** A digital twin could serve as a **controller** for stimulation, choosing target, frequency and timing per patient as the substrate changes. The inputs would be SV2A PET, 7T structure and EEG. That would make DBS, TI or tACS adaptive, a "closed-loop dosing" concept. **Counter:** no prospective study shows that TVB-guided intervention outperforms standard practice in AD. The models are fitted at the level of regional mean fields and say nothing about stored content. The concept is plausible but entirely untested clinically. The epilepsy precedent, the EPINOV trial of TVB-guided surgery, is outside AD and was not checked this session.

---

## 10. Synthesis for the roadmap

### Strongest verified details in our favour

1. **Larger gains in more impaired brains**, seen in three independent lines:
   - Grover 2022 (lower baseline MoCA → larger and more durable tACS gains; r ≈ −0.8).
   - Roeder 2024 (the authors say the most pronounced changes were in memory-impaired patients).
   - The fornix-DBS meta-analysis (transient gains in severe AD; none in mild AD).
2. **Surgery and stimulation are feasible at MMSE 2–16**, with a measurable short-term MMSE gain. This is Jiang 2022, NBM-DBS in advanced AD, n = 8.
3. **Stimulation can be timed or patterned to help a struggling network:**
   - Closed-loop LTC stimulation: +15% relative recall (Ezzyat 2018); +10.4% in 47 patients (Ezzyat 2023).
   - Theta-burst stimulation of entorhinal white matter (Titiz 2017).
   - Non-invasive TI reaches the hippocampus (Violante 2023).
4. **Cue-driven re-access works in moderate AD.** With SenseCam, 5 of 6 patients recalled more over two weeks and 4 of 5 at three months, with up to more than 3× the recall. Part of the deficit is retrieval, not erasure.
5. **Function can be rescued without rescuing memory.** GREAT goal attainment d ≈ 1.0, sustained to 9 months, n = 475 RCT. Spaced retrieval and errorless learning are applied into the severe range.
6. **Sleep oscillations remain modifiable in AD.** At-home acoustic stimulation increased SWS in AD (n = 11, n = 15).
7. **Measurement tools exist.** SV2A PET quantifies the remaining synaptic substrate in vivo. EM and expansion microscopy can map synapses ex vivo (H01; MICrONS with more than 500 million synapses; LICONN).

### Strongest counter-evidence

1. **Every adequately powered sham-controlled trial in AD failed its primary endpoint.**
   - ADvance fornix DBS (n = 42): no 12-month separation, and possible *harm* under 65.
   - HOPE 40 Hz (n = 673): failed, with the only signal in *mild* AD.
   - ADvance II results remain unpublished almost three years after primary completion.
   - The 2025 fornix-DBS meta-analysis gives a pooled SMD of about 0.
2. **Positive invasive-stimulation data come almost entirely from epilepsy patients** with fairly intact MTL, effects lasting minutes to hours, and n ≤ 47. Open-loop MTL stimulation can *impair* memory (Jacobs 2016).
3. **The substrate disappears.** Hippocampal synapse density is already 41% lower at the MCI-to-mild stage (SV2A). Prostheses need CA3 input to model and CA1 output to drive.
4. **Physiological enhancement does not reliably translate into memory.** Several closed-loop acoustic studies, including in amnestic MCI, enhanced slow oscillations without a memory gain.
5. **Reading content is not possible yet.** No one has decoded a non-trivial memory from a static connectome even in mouse (the prize is unclaimed). Engram traces look like distributed changes in synaptic weight (Uytiepo 2025), not readable motifs. BCIs decode *motor output* at about 10 bits/s and do not read memory.
6. **Behavioural gains are item-specific and small.** Reminiscence gives cognition SMD 0.11, not sustained. GREAT had no secondary-outcome effects. SenseCam benefits apply only to reviewed events.

### Items to verify before citing (UNVERIFIED list)

- Koch 2022 precuneus rTMS (Brain).
- Violante 2023 sample size and effect size.
- HOPE numeric subgroup results (secondary coverage only).
- ADvance II results (none found).
- Whether the Jiang 2022 effect held at 12 months.
- Woodberry 2015 DOI and pages; Berry 2007 page range.
- Wairagkar 2025 and Littlejohn 2025 speech-BCI papers.
- Synchron bandwidth.
- SV2A in advanced (moderate-to-severe) AD.
- 7T resolution figure.
- EBRAINS 2024 Alzheimer's & Dementia title and authors.
- Whether Fernández 2022 reactivation was during sleep or wakefulness, and its effect sizes.
- Digital memory aids in moderate-to-severe AD (gap not searched).
