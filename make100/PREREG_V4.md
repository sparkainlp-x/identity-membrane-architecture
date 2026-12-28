# PREREGISTRATION V4 — gated observer / gated nucleus (make100 repair)

Frozen: 2026-12-28, after V3 deep results, before V4 code.
V3 scored 18/20 (set E) + 18/20 (set F). Breaks kept forever:
- D10 blind observer Ko=2 fingerprint 0.945 / 0.945 vs bar <= 0.85.
  Diagnosis: lattice neighbours + aware nucleus protect the
  fingerprint more than predicted; a Ko=2 blind observer only
  rewrites it to 0.945, it does not erase it.
- D15 detuned nucleus identity 0.844 / 0.843 vs bar >= 0.85.
  Alignment was excluded (-0.210) but the rotating pull still
  dragged houses identity just under the bar.

Legitimate mechanism repair (architecture's own law, dual gate):
an observer / nucleus is admitted only under identity + consent /
agreement. No consent: observer delta exactly 0, fingerprint
untouched. Detuned nucleus: coupling admitted only while its phase
agrees with the lattice (cos(phi) > 0); disagreement closes the
gate. Bars for D1..D20 unchanged and not rerun; V4 claims E1..E6
are new, frozen here, on fresh disjoint seeds.

Fresh disjoint seeds:
- Set G: 2026123110..2026123117
- Set H: 2026223110..2026223117
Ensemble mean bars; exact claims per seed.

## Claims and bars
- E1 Gated blind observer, no consent, Ko=8: fingerprint >= 0.99
  (observer changes nothing without consent, however strong).
- E2 Blind observer WITH consent, Ko=8: fingerprint <= 0.45
  (a consented strong blind observer does rewrite).
- E3 Aligned observer with consent, Ko=8: fingerprint >= 0.99.
- E4 Gated detuned nucleus (Delta=3, agreement gate): houses
  identity >= 0.90 and nucleus alignment <= 0.35. Excluded and
  no longer dragging.
- E5 Gated matched nucleus (Delta=0): identity >= 0.95,
  alignment >= 0.95. The gate does not block agreement.
- E6 Consented blind observer sweep Ko in {1,2,4,8}: fingerprint
  monotone non-increasing in Ko (within 0.01) and Ko=8 <= 0.45.
  Observer erasure has a strength threshold, measured not assumed.

Classical toy only; no consciousness/brain/medical/quantum claim.
Zero external replication.
