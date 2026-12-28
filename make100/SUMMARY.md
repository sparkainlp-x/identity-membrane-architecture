# SUMMARY — make100 deep round (V3 + V4, 28 Dec 2026)

Classical toy only. Instrument to ask the consciousness question
cleanly; no consciousness/brain/medical/quantum claim. Zero external
replication. V1 17/18+17/18 and V2 18/18+18/18 stand, C15 break kept.

## Preregistrations (frozen before code / before repair)
- PREREG_V3.md sha256 `d89a1e13c9337672d994768b58a0a70bac6601130f818c71b8eac0096f620037`
- PREREG_V4.md sha256 `1f8c8009a5115de91ac6c73f2d9e993c83947caa3e66203a7d8a1fcaee002094`

## Scores
- V3 set E (seeds 2026123010..17): **18/20**
- V3 set F (seeds 2026223010..17): **18/20**
- V4 set G (seeds 2026123110..17): **6/6**
- V4 set H (seeds 2026223110..17): **6/6**
- Tests: 7/7 (`test_deep.py`, pytest-compatible)

## Breaks kept forever (V3)
- D10 FAIL both sets: blind observer Ko=2 fingerprint 0.945 / 0.945
  vs bar <= 0.85. Lattice neighbours + aware nucleus protect the
  fingerprint more than predicted.
- D15 FAIL both sets: detuned nucleus identity 0.844 / 0.843 vs bar
  >= 0.85 (alignment excluded at -0.210, rotating pull still dragged).
- V4 repair = architecture's own dual gate: observer admitted only
  with consent; detuned nucleus coupling admitted only while its
  phase agrees with the lattice. New preregistration, fresh seeds,
  D-bars unmoved and not rerun.

## Key measured numbers (V3 E/F, V4 G/H)
- Two nuclei: agreement untwists R 1.000 winding 0; conflict pi apart
  cancels exactly, twist survives R 0.000 winding 1.
- Jitter spectrum: correlated (rho 0.9) tracked transfer 0.953;
  white tracked 0.684 / 0.681. Spectrum decides repairability.
- Houses + nucleus: aware identity 1.000 diversity 0.994; blind
  diversity 0.027. Cross-home coupling 3.0 diversity 0.029 vs
  weak 0.975. Connection strength has an erasure side.
- Gate attacks replay/revoked/forged/metric-only: delta exactly 0.0;
  federation both-legs-required exact; rotation invariance exact.
- Scaling: twist trapped and nucleus untwists at n=8/16/32; weak
  nucleus Kn=0.2 R 0.244 (n=8) -> 0.747 (n=32).
- Inverter position: middle row 1.000, edge row 0.111, centre 0.309.
- Delay+jitter frontier: predictor delay-invariant (spread 0.004),
  jitter floor 0.803; no predictor half-delay 0.196.
- Two membranes series: sign twice +0.999 / once -0.999; delay
  half+half = full period 1.000; noise compounds 0.708 -> 0.577/0.569.
- Energy-paid utility: argmax Kn=0.35, U 0.965 vs U(Kn=3) 0.700.
  Threshold cliff: R(Kn=0.2) 0.244 -> R(Kn=0.5) 1.000.
- Anneal R 1.000 vs stay-hot R 0.119 / 0.153.
- Inverter as fingerprint: aware 1.000 raw R 0.000; blind 0.000.
- V4 gated observer: no consent Ko=8 fingerprint 1.000; consented
  blind Ko=8 fingerprint 0.161; aligned Ko=8 1.000. Sweep cliff:
  Ko1 0.988, Ko2 0.945, Ko4 0.507, Ko8 0.161.
- V4 gated detuned nucleus: identity 0.980 / 0.979 (was 0.844
  ungated), alignment -0.038; matched identity 1.000 alignment 1.000.

## Files
membrane_deep.py, audit_deep.py, audit_v4.py, test_deep.py,
PREREG_V3.md/.sha256, PREREG_V4.md/.sha256, results_deep.json,
results_v4.json, SUMMARY.md. Run: `python3 audit_deep.py`,
`python3 audit_v4.py`, `python3 test_deep.py` (or root `run_all.py`).

## Next falsifiable step
External replication of the 76-claim kit + this deep round by an
outside runner; then two-nuclei conflict with unequal strengths
(cancellation point), jitter spectrum with adaptive predictor order,
and observer cliff location vs lattice strength. Real EEG/human
research only with a credentialed collaborator.
