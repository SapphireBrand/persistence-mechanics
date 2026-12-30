# Charged-kaon radiative decay benchmark

Historical comparison results from external continuum models. The implementations used for these runs were removed from the active PM simulation. The numbers below describe those earlier runs and can serve as comparison targets.

## Order-p⁶ axial loops and counterterm scan

The sampler evaluates the published complex loops for A₁ and A₂ at μ = 770 MeV, including the two-pion absorptive part in A₁. It also supports the local A₄ term. A₃ retains its order-p⁴ kaon pole in both channels because the cited calculation does not give its order-p⁶ correction. The one-loop vector functions and the inclusive clock stay as in the previous benchmark. [Kubis et al., Sec. 3.2 and Appendix C](https://arxiv.org/abs/hep-ph/0611366)

The central run sets the unknown finite axial counterterms to zero at this scale. The scan keeps the loop scale fixed and evaluates four corners. One signed parameter varies A₁ and A₂ together according to the scale-variation estimate in Eq. 3.5. A second signed parameter varies A₄ independently according to Eq. 3.6. The spread is a sensitivity estimate for those directions. A fit of the counterterms or a full higher-order error budget would require additional input.

One million common weighted phase-space proposals per channel, using NumPy seed 61480, were integrated in all six cases, including the order-p⁴ axial reference. The columns below use the same rest-frame cuts and normalizations as the earlier benchmark. Experimental uncertainties and absolute Monte Carlo errors exceed the paired shifts.

| Cut and denominator | Order-p⁴ axial | Order-p⁶ central | Counterterm scan | Measurement |
|---|---:|---:|---:|---:|
| Positron R1 (>10 MeV, >10°), % of inclusive electronic channel | 1.73749 | 1.73724 | 1.73602–1.73849 | 1.715 ± 0.011 NA62 |
| Positron R2 (>30 MeV, >20°), % of inclusive electronic channel | 0.61864 | 0.61841 | 0.61725–0.61959 | 0.609 ± 0.006 NA62 |
| Positron R3 (>10 MeV, 0.6 < cos θ < 0.9), % of inclusive electronic channel | 0.53789 | 0.53786 | 0.53770–0.53802 | 0.533 ± 0.004 NA62 |
| Muon (>30 MeV, >20°), 10⁻⁵ of all charged kaon decays | 2.03755 | 2.03542 | 2.02520–2.04591 | 1.58 ± 0.47 E787 and 2.40 ± 0.78 KEK-E470 |
| Muon (30–60 MeV, any angle), 10⁻⁵ of all charged kaon decays | 1.46315 | 1.46262 | 1.45994–1.46533 | 1.10 ± 0.32 E787 |

Under the shared cut, the counterterm scan moves the positron rate by about ±0.19% and the muon rate by about ±0.5% relative to the central loop prediction. Agreement with the cited measurements is materially the same. [NA62](https://arxiv.org/abs/2304.12271) · [E787](https://arxiv.org/abs/1003.3609) · [KEK-E470](https://arxiv.org/abs/hep-ex/0512068)

The spectra are conditional on the shared >30 MeV and >20° cuts. Each entry gives the central fraction and the range across the four counterterm corners.

| Photon energy (MeV) | Positron branch | Muon branch |
|---|---:|---:|
| 30–45 | 29.575% (29.530–29.619%) | 45.968% (45.786–46.146%) |
| 45–60 | 19.672% (19.651–19.693%) | 24.260% (24.210–24.308%) |
| 60–80 | 17.731% (17.726–17.736%) | 16.505% (16.476–16.533%) |
| 80–100 | 12.162% (12.153–12.172%) | 7.943% (7.875–8.013%) |
| 100–130 | 11.641% (11.616–11.667%) | 4.441% (4.350–4.534%) |
| 130–160 | 6.284% (6.262–6.307%) | 0.845% (0.810–0.882%) |
| Above 160 | 2.934% (2.921–2.946%) | 0.039% (0.036–0.042%) |

| Lepton–photon angle cosine | Positron branch | Muon branch |
|---|---:|---:|
| −1 to 0 | 13.327% (13.244–13.412%) | 32.676% (32.528–32.826%) |
| 0 to 0.6 | 26.246% (26.242–26.249%) | 41.625% (41.544–41.704%) |
| 0.6 to 0.9 | 43.937% (43.878–43.996%) | 23.420% (23.356–23.483%) |
| 0.9 to cos 20° | 16.490% (16.461–16.517%) | 2.279% (2.274–2.284%) |

| Charged-lepton energy (MeV) | Positron branch | Muon branch |
|---|---:|---:|
| 0–40 | 23.244% (23.239–23.248%) | 0.000% (0.000–0.000%) |
| 40–80 | 28.079% (28.064–28.094%) | 0.000% (0.000–0.000%) |
| 80–120 | 27.565% (27.564–27.567%) | 6.529% (6.467–6.593%) |
| 120–160 | 17.184% (17.174–17.193%) | 51.564% (51.518–51.610%) |
| 160–200 | 3.907% (3.904–3.910%) | 39.584% (39.482–39.686%) |
| Above 200 | 0.022% (0.022–0.022%) | 2.323% (2.315–2.330%) |

The largest changes in a normalized bin relative to the central loop spectrum were 0.084 percentage points in the positron channel and 0.182 in the muon channel. The 5 MeV resolved rates relative to Born used in production are 0.05824121 and 0.00274269. They partition the existing inclusive widths, so the lifetime is 12.49417 ns. Direct Feynman-parameter quadrature, the physical two-pion branch, the axial Ward identity and full-chain reversal are covered by regression tests.

## Momentum-dependent one-loop structure functions

The default sampler evaluates the real order-p⁴ functions V₁, V₂ and V₃ at the invariants of each event, using the three charged-channel meson loops of Bijnens, Ecker and Gasser and the bremsstrahlung separation of Kubis et al. The order-p⁴ axial coefficients are constants. The axial tensor still uses the event momenta and retains the kaon pole in the muonic calculation. Both V₄ and A₄ vanish at this order. Momentum-dependent axial loop corrections first appear at higher chiral order. [Bijnens, Ecker and Gasser, Eq. 5.21, Table 9 and Appendix A](https://arxiv.org/abs/hep-ph/9209261) · [Kubis et al., Secs. 3.1–3.2](https://arxiv.org/abs/hep-ph/0611366)

The benchmark reused the same million proposals per channel, NumPy seed 61480, and the same cuts and weights apart from the vector functions. The small changes below use paired samples. The absolute integration errors are much larger and appear in the constant-coefficient benchmark below.

| Cut and denominator | Constant structure coefficients | With momentum dependence | Paired change |
|---|---:|---:|---:|
| Positron R1 (>10 MeV, >10°), % of inclusive electronic channel | 1.73749107 | 1.73749168 | +0.00000061 percentage points |
| Positron R2 (>30 MeV, >20°), % of inclusive electronic channel | 0.61864397 | 0.61864464 | +0.00000067 percentage points |
| Positron R3 (>10 MeV, 0.6 < cos θ < 0.9), % of inclusive electronic channel | 0.53789047 | 0.53789098 | +0.00000051 percentage points |
| Muon (>30 MeV, >20°), 10⁻⁵ of all charged kaon decays | 2.03761160 | 2.03755076 | −0.00006085 |
| Muon (30–60 MeV, any angle), 10⁻⁵ of all charged kaon decays | 1.46316943 | 1.46314815 | −0.00002128 |

The extra displayed digits resolve the paired changes. Agreement with NA62, E787 and KEK-E470 is unchanged at experimental precision. Under the common cut, mean photon energy shifts from 71.74105 to 71.74115 MeV for the electronic channel and from 54.04734 to 54.04671 MeV for the muonic channel. The mean lepton energy changes by −0.00013 and +0.00040 MeV, respectively. Across the photon-energy and opening-angle bins below, the largest normalized change is 0.00010 percentage points for positrons and 0.00090 for muons. [NA62](https://arxiv.org/abs/2304.12271) · [E787](https://arxiv.org/abs/1003.3609) · [KEK-E470](https://arxiv.org/abs/hep-ex/0512068)

The 5 MeV resolved rates relative to Born are 0.058244 and 0.00274342 at the precision used to partition the existing inclusive rates. The 12.49417 ns lifetime and full-chain inverse are preserved. Direct Feynman-parameter quadrature at separated invariants and the published soft-point limit check the one-loop implementation.

## Constant-coefficient structure benchmark

This benchmark adds the vector and axial structure-dependent currents to finite-energy inner bremsstrahlung before summing spins and photon polarizations. It uses the common hadronic tensors of Eqs. 2.9 and 2.14 with the real, phase-space-averaged order-p⁴ coefficients of Table 2. The muon calculation keeps the massive lepton trace, including the longitudinal weak current. [Kubis et al., Eqs. 2.9 and 2.14 and Table 2](https://arxiv.org/abs/hep-ph/0611366)

The paired calculation used the same one million four-body proposals per channel, with NumPy seed 61480 and blocks of 5,000. The same weights were evaluated with and without the structure currents. All values use the normalization and rest-frame cuts of the finite-energy benchmark below.

| Cut and denominator | Bremsstrahlung only | Coherent result | Measurement |
|---|---:|---:|---:|
| Positron R1 (>10 MeV, >10°), % of inclusive electronic channel | 1.7449 | 1.7375 ± 0.0039 | 1.715 ± 0.011 NA62 |
| Positron R2 (>30 MeV, >20°), % of inclusive electronic channel | 0.6255 | 0.6186 ± 0.0020 | 0.609 ± 0.006 NA62 |
| Positron R3 (>10 MeV, (0.6<cos	heta<0.9)), % of inclusive electronic channel | 0.5389 | 0.5379 ± 0.0024 | 0.533 ± 0.004 NA62 |
| Muon (>30 MeV, >20°), (10^{-5}) of all charged kaon decays | 2.092 | 2.038 ± 0.004 | 1.58 ± 0.47 E787; 2.40 ± 0.78 KEK-E470 |
| Muon (30–60 MeV, any angle), (10^{-5}) of all charged kaon decays | 1.479 | 1.463 ± 0.004 | 1.10 ± 0.32 E787 |

The common-cut interference and structure-only terms are respectively −0.006967 and +0.000121 percentage points for positrons, and −0.05591 and +0.00158 in units of (10^{-5}) for muons. The net changes are −1.09% and −2.60% relative to bremsstrahlung alone. In Born normalization the electronic change is −0.00702 percentage points, close to the published electronic difference of −0.007 in the same units. The quoted simulation uncertainties describe numerical integration only. [Kubis et al., Table 6](https://arxiv.org/pdf/hep-ph/0611366#page=8) · [NA62](https://arxiv.org/abs/2304.12271) · [E787](https://arxiv.org/abs/1003.3609) · [KEK-E470](https://arxiv.org/abs/hep-ex/0512068)

Photon-spectrum fractions below are conditional on the common cut. The mean photon energy moves from 72.06 to 71.74 MeV in the electronic channel and from 54.75 to 54.05 MeV in the muonic channel. The mean lepton energies move from 79.59 to 79.58 MeV and from 154.73 to 155.02 MeV, respectively.

| Photon energy (MeV) | Positron IB → coherent | Muon IB → coherent |
|---|---:|---:|
| 30–45 | 29.33% → 29.57% | 45.08% → 45.93% |
| 45–60 | 19.56% → 19.67% | 24.04% → 24.25% |
| 60–80 | 17.71% → 17.73% | 16.67% → 16.51% |
| 80–100 | 12.22% → 12.16% | 8.28% → 7.96% |
| 100–130 | 11.78% → 11.65% | 4.87% → 4.46% |
| 130–160 | 6.40% → 6.29% | 1.01% → 0.85% |
| Above 160 | 3.00% → 2.94% | 0.05% → 0.04% |

| Lepton–photon angle cosine | Positron IB → coherent | Muon IB → coherent |
|---|---:|---:|
| −1 to 0 | 13.80% → 13.34% | 33.49% → 32.71% |
| 0 to 0.6 | 26.28% → 26.25% | 41.22% → 41.61% |
| 0.6 to 0.9 | 43.60% → 43.93% | 23.05% → 23.41% |
| 0.9 to (cos20^circ) | 16.32% → 16.48% | 2.24% → 2.28% |

The constant-coefficient 5 MeV resolved rates relative to Born were 0.058244 and 0.00274345. Gauge checks replace the polarization vector with the photon momentum separately for the structure and bremsstrahlung currents. Full-chain tests reverse both channels with the coherent sampler's photons present.

## Finite-energy inner bremsstrahlung

The finite-energy implementation uses the charged-kaon pole, the lepton propagator and spin numerator, and the contact and form-factor difference terms of Eqs. 2.2 and 2.13. It retains both lepton masses and uses the existing vector and scalar form factors. It sums the two transverse photon polarizations on the exact four-body phase space. The separately transverse structure-dependent tensors remain outside this calculation. [Kubis et al., Eqs. 2.2 and 2.13](https://arxiv.org/abs/hep-ph/0611366)

The benchmark used one million independent weighted four-body proposals per lepton, in blocks of 5,000 using NumPy seed 61480 per channel. The cuts were applied to the final-state lepton and photon in the kaon rest frame. The rate weights integrate to the radiative width divided by the Born width. The table divides by the existing inclusive radiative factor, using the same measured absolute normalization as the soft benchmark for the muon entries.

| Cut and denominator | Soft model | Finite-energy inner bremsstrahlung | Measurement |
|---|---:|---:|---:|
| Positron R1 (>10 MeV, >10°), % of inclusive electronic channel | 2.397 ± 0.015 | 1.745 ± 0.004 | 1.715 ± 0.011 NA62 |
| Positron R2 (>30 MeV, >20°), % of inclusive electronic channel | 0.940 ± 0.010 | 0.6255 ± 0.0020 | 0.609 ± 0.006 NA62 |
| Positron R3 (>10 MeV, (0.6<cos	heta<0.9)), % of inclusive electronic channel | 0.750 ± 0.009 | 0.5389 ± 0.0024 | 0.533 ± 0.004 NA62 |
| Muon (>30 MeV, >20°), (10^{-5}) of all charged kaon decays | 5.35 ± 0.13 | 2.092 ± 0.004 | 1.58 ± 0.47 E787; 2.40 ± 0.78 KEK-E470 |
| Muon (30–60 MeV, any angle), (10^{-5}) of all charged kaon decays | 3.07 ± 0.10 | 1.479 ± 0.004 | 1.10 ± 0.32 E787 |

Monte Carlo errors quantify the integration only. The finite-energy terms remove about 95% of the positron R2 excess relative to NA62 and 86% of the muon common-cut excess relative to the E787 central value. With the same common cut, the simulated fraction of photons above 80 MeV falls from 36.9% to 33.4% in the positron channel and from 23.3% to 14.2% in the muon channel. The muon 30–60 MeV energy-only window divided by its common-cut rate changes from 0.574 to 0.707, close to the 0.696 extrapolation based on chiral perturbation theory in E787. [NA62](https://arxiv.org/abs/2304.12271) · [E787](https://arxiv.org/abs/1003.3609) · [KEK-E470](https://arxiv.org/abs/hep-ex/0512068)

The 5 MeV resolved rates relative to the Born rates were 0.05832 and 0.002763. The chains convert these to probabilities within their existing inclusive rates and sample the resolved momenta from a fresh pool of 2,048 weighted proposals per event. Across 160 pools, averaging the per-pool common-cut fractions changed each result by under 0.05% relative to pooling all importance weights. The inclusive lifetime remains 12.49417 ns. Ward-identity, on-shell, conservation and full-chain reversal tests cover both lepton species.

## Leading soft-photon baseline

One million events per inclusive semileptonic channel were drawn with the existing Born sampler and soft-photon recoil kernel, with respective Python random seeds 29019 and 52992 in each channel. The kernel's resolution threshold was 5 MeV. The cuts below use the photon and the **outgoing** charged lepton after recoil, in the kaon rest frame. Uncertainties on the simulated fractions are binomial sampling errors and exclude uncertainty in the soft approximation.

## Branching fractions

The positron ratios use all inclusive electronic semileptonic events as the denominator, as in NA62. The muon absolute fractions use the measured inclusive muonic branching fraction of 0.03233 to isolate the radiation model. Using the project's inclusive branching fraction for this conversion gives (6.02	imes10^{-5}) for the common cut, compared with (5.35	imes10^{-5}) using the measured normalization. [NA62, Eq. 1.1 and Sec. 4.5](https://arxiv.org/abs/2304.12271) · [KLOE inclusive normalization](https://arxiv.org/abs/0712.3841)

| Channel and rest-frame cuts | Accepted model events | Soft model | Measurement |
|---|---:|---:|---:|
| Positron R1, photon >10 MeV and angle >10° | 23,968 | (2.397 ± 0.015)% of inclusive (K_{e3}) | (1.715 ± 0.011)% NA62 |
| Positron R2, photon >30 MeV and angle >20° | 9,401 | (0.940 ± 0.010)% of inclusive (K_{e3}) | (0.609 ± 0.006)% NA62; (0.587 ± 0.018)% OKA |
| Positron R3, photon >10 MeV and (0.6<cos	heta<0.9) | 7,497 | (0.750 ± 0.009)% of inclusive (K_{e3}) | (0.533 ± 0.004)% NA62 |
| Muon, photon >30 MeV and angle >20° | 1,656 | (5.35 ± 0.13) × 10⁻⁵ of all (K^+) | (1.58 ± 0.47) × 10⁻⁵ E787; (2.40 ± 0.78) × 10⁻⁵ KEK-E470 |
| Muon, 30 < photon energy <60 MeV, with any angle | 950 | (3.07 ± 0.10) × 10⁻⁵ of all (K^+) | (1.10 ± 0.32) × 10⁻⁵ E787 |

Quoted experimental statistical and systematic errors are combined in quadrature where separate. Muon model errors in the table come from simulation statistics. [NA62](https://arxiv.org/abs/2304.12271) · [OKA](https://arxiv.org/abs/2010.07983) · [E787](https://arxiv.org/abs/1003.3609) · [KEK-E470](https://arxiv.org/abs/hep-ex/0512068)

## Spectrum and angle checks

The positron overprediction is already present in R1, where the model is 40% high. The excess reaches 54% in R2. R2 retains 39.2% of model R1 events, compared with 35.5% in NA62, so scaling the model's overall rate would leave too many events passing the harder joint cut. R3 retains 31.3% of R1 in the model and 31.1% in NA62, indicating agreement for that coarse angular fraction at the 10 MeV threshold. R1 and R2 change both energy and angle, so the comparison does not identify a unique photon energy where the approximation breaks down. [NA62, Table 1 and Sec. 4.5](https://arxiv.org/abs/2304.12271)

In the muon channel, the 30–60 MeV result already exceeds E787 by a factor of 2.8. The ratio of that energy-only band to the common energy-and-angle cut is 0.574 in the model. The chiral perturbation theory extrapolation used by E787 gives (0.437/0.628=0.696). The two selections differ in their angle requirements, and the published E787 fractions share that extrapolation. This is a comparison with the experiment's theory-based shape correction. [E787, Sec. V](https://arxiv.org/pdf/1003.3609#page=10)

### Simulated spectra under the common cut

Each column is the fraction of that channel's events passing photon energy >30 MeV and lepton–photon angle >20°. The mean photon energies were 75.5 MeV for the positron channel and 62.0 MeV for the muon channel. The mean lepton energies were 75.4 and 143.2 MeV, respectively.

| Photon energy (MeV) | Positron channel | Muon channel |
|---|---:|---:|
| 30–45 | 25.7% | 35.0% |
| 45–60 | 19.3% | 21.7% |
| 60–80 | 18.1% | 20.0% |
| 80–100 | 13.0% | 12.1% |
| 100–130 | 13.1% | 9.1% |
| 130–160 | 7.1% | 2.0% |
| Above 160 | 3.8% | 0.06% |

| Lepton–photon angle cosine | Positron channel | Muon channel |
|---|---:|---:|
| −1 to 0 | 10.9% | 33.3% |
| 0 to 0.6 | 26.1% | 41.2% |
| 0.6 to 0.9 | 45.8% | 23.2% |
| 0.9 to (cos20^circ) | 17.3% | 2.3% |

The available OKA photon-energy and angle plots and KEK-E470 muon momentum, photon-energy and angle plots are reconstructed distributions with detector selection. E787 also uses a detector-level comparison in Fig. 10. A bin-by-bin residual against the unsmeared model would mix physics differences with detector response and cuts. The published cut-integrated fractions above provide the quantitative comparison. The excess shows that the leading soft kernel is insufficient at these cuts. The comparison cannot isolate which finite-energy bremsstrahlung, recoil or structure-dependent terms account for it. [OKA, Figs. 5–6](https://arxiv.org/abs/2010.07983) · [KEK-E470, Fig. 3](https://arxiv.org/pdf/hep-ex/0512068#page=6) · [E787, Figs. 1 and 10](https://arxiv.org/abs/1003.3609)
