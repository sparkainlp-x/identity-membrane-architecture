# SUMMARY — identity-membrane-architecture (28 Dec 2026)

One classical toy engine, eight laws, preregistered. Instrument to ask the
consciousness question cleanly; no consciousness/brain/medical/quantum
claim. Zero external replication.

## Preregistrations (frozen before code / before repair)
- PREREG.md sha256 `badfd3da6f9c2687a374c781cc555453892d74beb6909d053b5a8a9a886523b3`
- PREREG_V2.md sha256 `5d19e757659b9c700ff5a110a65ae8c2539503f3828de142480d4427014115ca`

## Scores (ensemble mean of 8 seeds per set, bars frozen)
- V1 set A (seeds 2026122810..17): **17/18**
- V1 set B (seeds 2026222810..17): **17/18**
- V2 set C (seeds 2026122910..17): **18/18**
- V2 set D (seeds 2026222910..17): **18/18**
- Tests: 7/7 (`test_membrane.py`, pytest-compatible)

## Break kept forever
- V1 C15 FAIL both sets: offset-aware nucleus fingerprint 0.376 (A) /
  0.351 (B) vs bar >= 0.99. Plain neighbour coupling fights the identity
  offsets. V2 repair = lattice neighbours (agreement on theta - offset),
  new preregistration, fresh seeds, bars unmoved: C15 aware = 1.000 both
  sets, blind = -0.006 / -0.008.

## Key measured numbers (V2 sets C/D; V1 identical except C15)
- C1 inverter match 1.000 vs all-plus 0.111; C2 half-ring flip 0.000.
- C3 timing 1.000 / 0.000; C4 alternating rescues half, destroys full.
- C5 delay 1.000 -> 0.000, predictor restores 1.000.
- C6 jitter 2.0 transfer 0.801 / 0.802 with predictor; no jitter 1.000.
- C7 forged/no-consent delta exactly 0.0; C8 metric never gates, exact.
- C9 lattice 1.000, raw R 0.023; C10 wrong template 0.158 / 0.172.
- C11 houses identity 0.999, diversity 0.975, global R 0.025.
- C12 forced sync R 1.000, identity 0.000.
- C13 twist R 0.000, winding 1; C14 nucleus R 1.000, winding 0,
  weak nucleus R 0.244.
- C16 utility argmax interior (mean K 3.5 across seeds, arms 2 and 4),
  Umax 0.653 / 0.650 vs U(K=8) 0.353 / 0.352.
- C17 sign flip -0.999; C18 fidelity 0.999 at sigma 0.05,
  0.299 / 0.322 at sigma 2.8.

## Deep round make100 (V3 + V4, in make100/)
- PREREG_V3 sha256 `d89a1e13…`, PREREG_V4 sha256 `1f8c8009…`,
  both frozen before code / before repair.
- V3 set E (2026123010..17): **18/20**; set F (2026223010..17): **18/20**.
  Breaks kept: D10 blind observer Ko=2 fingerprint 0.945 vs bar
  <= 0.85; D15 detuned identity 0.844 / 0.843 vs bar >= 0.85.
- V4 set G (2026123110..17): **6/6**; set H (2026223110..17): **6/6**.
  Repair = dual gate on observer/nucleus; D-bars unmoved, not rerun.
  Gated blind observer no consent fingerprint 1.000, consented Ko=8
  0.161, sweep cliff Ko2 0.945 -> Ko4 0.507; gated detuned identity
  0.980 (was 0.844 ungated).
- Deep laws: two-nuclei conflict cancels exactly (twist survives);
  jitter spectrum tracked 0.953 correlated vs 0.684 white; houses +
  blind nucleus diversity 0.027 vs aware 0.994; gate attacks and
  federation exact 0.0; scaling n=8/16/32 untwists, weak nucleus
  R 0.244 -> 0.747; delay+jitter predictor floor 0.803; two-membrane
  noise compounds 0.708 -> 0.577; utility argmax Kn=0.35; anneal
  R 1.000 vs stay-hot 0.119/0.153. Detail: `make100/SUMMARY.md`.
- Deep tests: 7/7 (`make100/test_deep.py`).

## Files
membrane.py, audit.py, audit_v2.py, run_all.py, test_membrane.py,
PREREG.md/.sha256, PREREG_V2.md/.sha256, results.json, results_v2.json,
README.md, SUMMARY.md, LICENSE (AGPL-3.0), CITATION.cff, .zenodo.json,
docs/ (grand dossier, 1-page, falsifiable questions, assemblage dossier),
make100/ (membrane_deep.py, audit_deep.py, audit_v4.py, test_deep.py,
PREREG_V3/V4 + sha256, results_deep.json, results_v4.json, SUMMARY.md).

## Next steps (Jean's taps)
Create repo `identity-membrane-architecture`, say Done, push follows.
Then Zenodo toggle ON + release v1.0.0 for the DOI. External replication
remains the bottleneck: zero so far.
