# Alzheimer's disease as a combination lock

A tipping-point framework, a minimal network model, and falsifiable hypotheses for multi-target prevention.

**[Read the paper (PDF)](paper/alzheimer-combination-lock.pdf)** · Working paper, v0.1, December 2026 · Request for comments

---

## The question

Two anti-amyloid antibodies slow decline by roughly a quarter to a third over 18 months, yet nothing halts the disease. Benefit is larger when tau burden is low. Some carriers of protective variants tolerate heavy amyloid without ever developing dementia.

Are these separate facts, or are they the signature of a bistable system with a closing therapeutic window?

This paper treats Alzheimer's as a combination lock: seven therapeutic dials, 3⁷ = 2187 possible codes, one threshold. It then tries every code.

## What the model says

These are outputs of a mechanistic model calibrated qualitatively against the literature. They are **not** clinical trial results and not predictions for any individual.

| Finding | Value |
|---|---|
| Neocortex becomes permissive (ℛ_τ > 1) | 25–35 years before MCI |
| Point of no return | 5.8 years before untreated MCI (4.8–7.1 under ±25% parameter perturbation) |
| Share of the 2187 codes that still prevent MCI before 90 | collapses over roughly ten years |
| One year of anti-amyloid therapy at age 60 (APOE ε4/ε4) | MCI onset moves from 72.9 → 79.3 years (+6.4) |
| Saturation of that benefit | ~15–20 years of treatment; most of the gain is in the first year |
| Amyloid removal alone, once tau is self-sustaining | insufficient — local tau amplification must also drop by ≥ ~34% |
| Interventions acting on inter-regional spread alone | little leverage |

The structural result behind all of this is **hysteresis**: the healthy state and the disease state coexist over a range of parameters, so clearing the trigger does not undo the transition. Spread alone cannot destabilise the healthy state (Proposition 1); bistability and hysteresis follow from the amplification term (Proposition 2).

A practical corollary: because the transition is a fold bifurcation, it should be preceded by **critical slowing down** — rising variance and lag-1 autocorrelation in longitudinal biomarkers. That is a testable prediction on existing cohort data.

## The model

Eight regions (EC, HIP, ITG, LTC, PCC, IPL, PFC, PRIM) on a graph Laplacian, coupling amyloid, tau, microglial activation and neuronal integrity. It deliberately includes elements that mechanistic models often leave out:

- amyloid-independent entorhinal tauopathy (PART)
- activity-dependent tau release
- LATE / TDP-43 co-pathology
- cognitive reserve
- sex
- peripheral clearance

Seven intervention dials, each at three levels: anti-amyloid, tau ASO, anti-tau antibody, anti-inflammatory, vascular, reserve-building, hyperexcitability control.

## Reproducing the results

Pure NumPy, no other dependencies.

```bash
pip install numpy
cd model
python analyses.py      # trajectories, bifurcation, feasible codes, dose, duration, tornado, EWS
python analyses2.py     # R_tau, sensitivity
python phase2d.py       # 2-D phase scan
python phase_bounds.py  # phase boundary curves
```

Output lands in `data/` as plain `.dat` files, which is what the paper's figures are drawn from. `model/lockmodel.py` holds the model itself (`run()` is vectorised over intervention codes). `model/check.py` runs the calibration sanity checks.

To rebuild the paper: `xelatex lock.tex` twice, from `paper/`.

## Repository layout

```
paper/     the paper (PDF + LaTeX source)
model/     the model and the analysis scripts
data/      generated results, one .dat per figure
research/  literature dossiers (unverified working notes — see research/README.md)
docs/      landing page, plus a French interactive version of the model
```

## Status and limitations

This is a working paper by an independent contributor who is **not a neuroscientist**. It is published to be criticised.

Known limitations, stated plainly:

- The model is calibrated **qualitatively**. It reproduces Braak staging order, amyloid positivity ~20 years before MCI, MCI→dementia in 4–6 years, and APOE-dependent onset ages. It is not fitted to individual-level data and should not be used to predict anything for a person.
- Eight regions is a caricature of a brain.
- The intervention dials are idealised: each assumes a drug that does exactly one thing, perfectly, with no toxicity.
- The references in the paper have **not yet been verified one by one**. Some are likely wrong. Corrections are welcome and will be credited.
- The dossiers in `research/` are AI-assisted literature surveys with explicit unverified sections. Treat them as leads, not as citations.

## Feedback

Section 9 of the paper lists the specific points where expert input would change the model most. If you work on tau kinetics, network models of neurodegeneration, or trial design, the fastest way to be useful is to tell me which assumption is wrong and why.

Open an issue, or reply to the thread where you found this.

## License

Paper, text and figures: CC BY 4.0. Code: MIT. Use it, fork it, break it.
