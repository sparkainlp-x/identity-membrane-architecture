# PREREGISTRATION V3 — identity-membrane-architecture deep round (make100)

Frozen: 2026-12-28, before any deep-round code is written or run.
V1 17/18 + 17/18, V2 18/18 + 18/18 stand; the V1 C15 break is kept
forever. This round combines previous ideas in one classical toy engine:
two nuclei, jitter spectrum, houses + nucleus, gate attacks, scaling,
inverter position, delay/jitter frontier, observer, two membranes in
series, energy-paid utility, anneal vs stay-hot, detuned nucleus,
federation gate, cross-home erasure, rotation invariance, threshold
sharpness, inverter-as-fingerprint. Bars fixed below, never moved.
Any repair is PREREG_V4 on fresh disjoint seeds. Breaks kept forever.

Standing prompt (Jean): Make 100%. Use previous ideas. Deep analysis +
deep think. Review outside the box. Evaluation of all possible for
maximum scientific outcomes. Breakdown + deep analysis. Do all logic.

Scope: classical toy simulation only. Instrument to ask the
consciousness question cleanly. No claim about consciousness, brains,
medicine, or quantum mechanics. Zero external replication at freeze.

## Seeds (fresh, disjoint from sets A-D)
- Set E: 2026123010..2026123017 (8 seeds)
- Set F: 2026223010..2026223017 (8 seeds)
Each claim evaluated per seed; a claim passes a set if the ensemble
mean meets the bar. Exact-zero / exact-sequence claims must hold
per seed.

## Claims and bars (ensemble mean unless stated)
- D1 Two nuclei, agreement: two offset-aware nuclei at the same phase,
  Kn=0.75 each, lattice neighbours, winding-1 init: R >= 0.99,
  winding 0, fingerprint >= 0.99.
- D2 Two nuclei, conflict: two offset-aware nuclei pi apart, Kn=1.5
  each: forces cancel, twist survives R <= 0.10, winding 1.
- D3 Jitter spectrum: phase-error sigma=1.0, tracking predictor
  subtracts previous error. Correlated jitter (AR1 rho=0.9) tracked
  transfer >= 0.90; white jitter tracked <= 0.75; separation >= 0.15.
  Spectrum, not just size, decides repairability.
- D4 Houses + nucleus: 6 homes, nucleus Kn=3. Offset-aware (proposes
  each home centre): identity >= 0.95, diversity >= 0.90. Blind
  (proposes one global phase): diversity <= 0.40.
- D5 Gate attacks on unified engine: replayed nonce, revoked consent,
  forged identity, metric-only (score 0.99, no identity/consent) each
  change state by exactly 0.0 per seed; one legit identity+consent
  transfer is accepted (delta applied exactly).
- D6 Scaling twist: n in {8,16,32}, neighbour-only winding-1 init
  stays R <= 0.10, winding 1 at every n; nucleus Kn=1.5 untwists
  every n to R >= 0.99, winding 0.
- D7 Weak nucleus scaling: Kn=0.2 untwist R at n=32 exceeds R at n=8
  by >= 0.15 (neighbour stiffness falls as the ring grows).
- D8 Inverter position sweep (3x3, target (+,-,+) rows): middle-row
  flip match >= 0.99; edge-row flip <= 0.12; centre-only flip
  <= 0.35. Position, not count.
- D9 Delay+jitter+predictor frontier: phase jitter sigma=1.0.
  Predictor transfer is delay-invariant: spread across delay
  fractions {0, 0.25, 0.5} <= 0.03, and floored <= 0.85 by jitter.
  No predictor at half-period delay <= 0.25.
- D10 Observer: lattice ring + aware nucleus Kn=1.5 + observer Ko=2.
  Aligned observer (proposes psi+offset) fingerprint >= 0.99;
  blind observer (proposes psi) fingerprint <= 0.85.
- D11 Two membranes in series, sign and delay: sign flip twice
  fidelity >= 0.99, once <= -0.99 (low noise). Half-period delay
  twice (full period) transfer >= 0.99; half-period once <= 0.01.
- D12 Two membranes in series, noise: sigma=1.0 per stage. Series
  fidelity <= single-stage fidelity - 0.08 and >= 0.45. Noise
  compounds, sign does not.
- D13 Energy-paid utility: U(Kn)=R(Kn)-0.10*Kn, Kn in
  {0,0.1,0.2,0.35,0.5,0.75,1,1.5,3}, untwist arm. Argmax interior
  (not 0, not 3) and U(argmax) >= U(3)+0.10.
- D14 Anneal vs stay-hot: mean-field ring K=2, noise sigma annealed
  2.0 -> 0 final R >= 0.95; stay-hot sigma=2.0 final R <= 0.80.
- D15 Detuned nucleus with houses: matched nucleus alignment
  (mean cos of nucleus phase error) >= 0.95; detuned (Delta=3)
  alignment <= 0.35 while houses identity stays >= 0.85.
  Excluded, not dragged.
- D16 Federation gate: transfer through two membranes accepted only
  if BOTH membranes have identity+consent; any missing leg changes
  state by exactly 0.0 per seed; both legs present applies delta.
- D17 Cross-home erasure sweep: cross-home coupling 0.05 diversity
  >= 0.90; cross-home coupling 3.0 diversity <= 0.40. Connection
  strength has an erasure side.
- D18 Rotation invariance: rotating all phases and offsets together
  leaves fingerprint unchanged within 1e-9 per seed; rotating phases
  alone by pi negates fingerprint within 1e-9 per seed.
- D19 Threshold sharpness: untwist R(Kn=0.5) >= 0.95 and
  R(0.5)-R(0.2) >= 0.50. The nucleus threshold is a cliff, not a ramp.
- D20 Inverter as fingerprint: alternating offsets (0,pi,0,pi,...),
  aware nucleus + lattice neighbours fingerprint >= 0.99 while raw
  R <= 0.25; blind nucleus fingerprint <= 0.45.

## Honest limits declared in advance
Toy parameters, synthetic signals, architectural exact zeros,
Kuramoto proxies. "Membrane", "nucleus", "houses", "consciousness"
are metaphor labels / questions, never measured quantities.
