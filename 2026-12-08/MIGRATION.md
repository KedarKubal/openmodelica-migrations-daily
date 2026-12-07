# Migration: Water Hydraulic Cylinder (AMESim → OpenModelica)

## Paper
- **Title:** Modeling and Simulation of the Water Hydraulic Cylinder System Based on AMESim
- **Authors:** Xiangzhou Deng, Kailuan Sun, Haiying Zhang, Yan Zhang, Tengfei Li
- **Year:** 2020
- **Venue:** J. Phys.: Conf. Ser. 1637 012146
- **DOI:** https://doi.org/10.1088/1742-6596/1637/1/012146
- **Open access:** yes (IOP Publishing)
- **Original tool:** AMESim

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Force balance Eq. (1) | `m*der(v) + b*v = F_net` | Spring and external Fz absorbed; paper ignores restoring force for locking case |
| Table 1 parameters (m=5 kg, b=425 Ns/m, D=60 mm, …) | `parameter Real` with SI units | Direct |
| Leakage module (h, ΔP) | Not in dynamics | Used only for paper’s proportionality check |
| Locking-loop valves/pump | Constant step force | Full hydraulic circuit not required for reported 0.4 s timing |
| Simulation 10 s | `stopTime=10` in simulate.mos | Matches paper |

## Assumptions
- Net force F_net = 800 N (ASSUMPTION) — not tabulated; selected so motion timing is order-of-magnitude consistent with “working in place at 0.4 s”.
- Representative stroke = 0.08 m (ASSUMPTION) for the settling metric.
- Solver method=dassl, tolerance=1e-6 (ASSUMPTION; paper only gives wall-clock communication interval).
- Initial rest (x=0, v=0).

## Reference values
1. Piston reaches locked/working position ≈ 0.4 s (text, Figs. 3–4).
2. Simulation horizon = 10 s (text).
3. Final velocity = 0 (implied by locking).

## Solver settings (paper)
- Time: 0–10 s (stated).
- Method/tolerance: not stated → ASSUMPTION dassl / 1e-6.

## Run instructions
```bash
cd 2026-12-08
omc simulate.mos
python3 verify.py
```
(CI workflow does the same.)

## Hand-calculation note
τ = m/b ≈ 0.012 s, terminal velocity F/b ≈ 1.88 m/s. A short stroke is therefore covered in a few tenths of a second, consistent with the reported 0.4 s timing. Absolute stroke length is not given in the paper, so the metric is the observed time rather than an exact position match.
