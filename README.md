# HLTH-20766: Lean 4 Mathematical Model Formalization for HLTH-20766: hlth-20766-vaccine-mandates-lean4

[![Verify Lean 4](https://github.com/sntntHb/hlth-20766-vaccine-mandates-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20766-vaccine-mandates-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25467703.svg)](https://doi.org/10.5281/zenodo.25467703)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) resolution of the core mathematical, game-theoretic, and public-health ethics questions in **HLTH-20766** (Joan Stephenson, *"As Employers and Colleges Introduce COVID-19 Vaccine Mandates, Wider Use 'Remains an Open Question'"*, *JAMA Health Forum* **2**(4), e210874, 2021, `doi:10.1001/jamahealthforum.2021.0874`).

## Main Formalized Theorems (`VaccineMandatesResolution.lean`)

All theorems are proved over an arbitrary linearly ordered field `K` (plus exact rational witnesses over `RatQ`), with zero `sorry`, zero `admit`, zero custom `axiom`, and zero `native_decide`.

| # | Lean 4 Theorem | Mathematical Statement & Public-Health Meaning |
|---|---|---|
| **1** | `voluntary_nash_below_herd_immunity`, `free_rider_gap_exact_formula` | Proves that for $R_0 > 1$, efficacy $e \in (0,1]$ ($e R_0 > 1$), and any positive perceived vaccination-to-infection cost ratio $0 < r < e(1 - 1/R_0)$, the voluntary Nash equilibrium coverage $p_N$ lies strictly below herd immunity $p_H$ by the exact closed-form gap $p_H - p_N = \frac{r}{e R_0 (e - r)} > 0$. |
| **2** | `rank1_ngm_institutional_eradication`, `institutional_mandate_dominates_community` | For a two-group separable NGM $R_{\mathrm{eff}}(p_1, p_2) = \beta_0(\phi k_1^2 (1 - e p_1) + (1-\phi) k_2^2 (1 - e p_2))$ with high-contact institutional intensity $k_1 > k_2 > 0$, proves the exact per-dose reduction dominance $\beta_0 e (k_1^2 - k_2^2)\Delta\bar{p} > 0$ of employer/college mandates over general-community mandates and exact spillover elimination conditions. |
| **3** | `mandate_reactance_net_criterion`, `mandate_welfare_threshold`, `mandate_context_witness` | Formalizes psychological reactance backlash ($\Delta P = \alpha h - \rho v$) and the social-welfare mandate criterion $E(\alpha h - \rho v) > C_M$, with exact rational witnesses proving why narrow high-transmission mandates pass while high-reactance / low-transmission mandates fail. |
| **4** | `nuffield_portfolio_sos_optimum`, `persuasion_exceeds_coercion_when_cheaper` | Proves via exact SOS decomposition on the susceptibility-reduction frontier $t_1 t_2 = r^2$ ($r > 1$) with effort costs $a^2(t_1-1) + b^2(t_2-1)$ that a balanced portfolio achieves minimum cost $2abr - a^2 - b^2$ at $t_1^* = br/a,\; t_2^* = ar/b$, allocating strictly more effort to voluntary facilitation than coercion whenever $a < b$. |

## Verification

```bash
lean --version   # leanprover/lean4:v4.36.0
lean VaccineMandatesResolution.lean
python3 verify_all.py
```

## Files
- `VaccineMandatesResolution.lean`: Standalone zero-import Lean 4.36.0 formalization (`HLTH20766` namespace).
- `verify_all.py`: Independent randomized and exact-rational verification suite.

## Citation

- **Version DOI (v1.0.1):** [10.5281/zenodo.25467703](https://doi.org/10.5281/zenodo.25467703)
- **Concept DOI (all versions):** [10.5281/zenodo.25467702](https://doi.org/10.5281/zenodo.25467702)
- **Zenodo Record:** https://zenodo.org/records/25467703

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
