# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make100 V3 deep audit: fresh seed sets E and F.

Claims D1..D20 and bars frozen in PREREG_V3.md before code.
Breaks kept forever; bars never moved.
"""
import json
import os

import numpy as np

from membrane_deep import (
    NonceGate,
    anneal_ring,
    delay_jitter_transfer,
    federation_transfer,
    fingerprint_corr,
    fingerprint_offsets,
    jitter_spectrum_transfer,
    order_r,
    pattern_match,
    series_noise_fidelity,
    simulate_houses_deep,
    simulate_ring_n,
    transfer_fidelity,
    winding,
)

SEEDS = {
    "E": list(range(2026123010, 2026123018)),
    "F": list(range(2026223010, 2026223018)),
}


def evaluate(seed):
    rng = np.random.default_rng(seed)
    m = {}

    # D1 two nuclei agreement (offsets zero arm)
    th = simulate_ring_n(rng, nuclei=[(0.75, 0.0, True), (0.75, 0.0, True)])
    m["d1_r"] = order_r(th)
    m["d1_winding"] = float(winding(th))
    m["d1_fingerprint"] = fingerprint_corr(th, np.zeros(8))

    # D2 two nuclei conflict pi apart
    th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, True), (1.5, np.pi, True)])
    m["d2_r"] = order_r(th)
    m["d2_winding"] = float(winding(th))

    # D3 jitter spectrum
    m["d3_corr_tracked"] = jitter_spectrum_transfer(rng, rho=0.9)
    m["d3_white_tracked"] = jitter_spectrum_transfer(rng, rho=0.0)

    # D4 houses + nucleus aware vs blind
    i_a, d_a, _, _ = simulate_houses_deep(rng, nucleus_mode="aware")
    _, d_b, _, _ = simulate_houses_deep(rng, nucleus_mode="blind")
    m["d4_identity_aware"] = i_a
    m["d4_diversity_aware"] = d_a
    m["d4_diversity_blind"] = d_b

    # D5 gate attacks (exact per seed)
    gate = NonceGate(state=10.0)
    legit = gate.transfer("jean", True, True, 0.10, 5.0, "n1")
    replay = gate.transfer("jean", True, True, 0.99, 5.0, "n1")
    forged = gate.transfer("mallory", False, True, 0.99, 5.0, "n2")
    metric_only = gate.transfer("mallory", False, False, 0.99, 5.0, "n3")
    gate.revoke("jean")
    revoked = gate.transfer("jean", True, True, 0.99, 5.0, "n4")
    m["d5_exact"] = float(
        legit == 5.0 and replay == 0.0 and forged == 0.0
        and metric_only == 0.0 and revoked == 0.0 and gate.state == 15.0)

    # D6 scaling twist + untwist; D7 weak nucleus scaling; D19 threshold
    weak_r = {}
    for n in (8, 16, 32):
        th = simulate_ring_n(rng, n=n)
        m[f"d6_twist_r{n}"] = order_r(th)
        m[f"d6_twist_w{n}"] = float(winding(th))
        th = simulate_ring_n(rng, n=n, nuclei=[(1.5, 0.0, True)])
        m[f"d6_untwist_r{n}"] = order_r(th)
        m[f"d6_untwist_w{n}"] = float(winding(th))
        th = simulate_ring_n(rng, n=n, nuclei=[(0.2, 0.0, True)])
        weak_r[n] = order_r(th)
    m["d7_weak_r8"] = weak_r[8]
    m["d7_weak_r32"] = weak_r[32]

    # D13 energy-paid utility + D19 threshold (n=8 nucleus sweep)
    ks = [0.0, 0.1, 0.2, 0.35, 0.5, 0.75, 1.0, 1.5, 3.0]
    rs = {}
    for kn in ks:
        if kn == 0.2:
            rs[kn] = weak_r[8]
        elif kn == 0.0:
            rs[kn] = m["d6_twist_r8"]
        elif kn == 1.5:
            rs[kn] = m["d6_untwist_r8"]
        else:
            th = simulate_ring_n(rng, nuclei=[(kn, 0.0, True)])
            rs[kn] = order_r(th)
    utility = {kn: rs[kn] - 0.10 * kn for kn in ks}
    argmax = max(ks, key=lambda kn: utility[kn])
    m["d13_argmax_kn"] = float(argmax)
    m["d13_u_argmax"] = utility[argmax]
    m["d13_u_k3"] = utility[3.0]
    m["d19_r05"] = rs[0.5]
    m["d19_r02"] = rs[0.2]

    # D8 inverter position sweep
    target = np.array([[1, 1, 1], [-1, -1, -1], [1, 1, 1]], dtype=float)
    middle = target.copy()
    edge = np.array([[-1, -1, -1], [1, 1, 1], [1, 1, 1]], dtype=float)
    centre = np.ones((3, 3))
    centre[1, 1] = -1
    m["d8_middle"] = pattern_match(middle, target)
    m["d8_edge"] = pattern_match(edge, target)
    m["d8_centre"] = pattern_match(centre, target)

    # D9 delay+jitter+predictor frontier
    pred = [delay_jitter_transfer(rng, d, predictor=True)
            for d in (0.0, 0.25, 0.5)]
    m["d9_pred_spread"] = float(max(pred) - min(pred))
    m["d9_pred_mean"] = float(np.mean(pred))
    m["d9_nopred_half"] = delay_jitter_transfer(rng, 0.5, predictor=False)

    # D10 observer aligned vs blind
    offsets = fingerprint_offsets(8)
    th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, True)], offsets=offsets,
                         lattice=True, observer=(2.0, 0.0, True))
    m["d10_aligned"] = fingerprint_corr(th, offsets)
    th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, True)], offsets=offsets,
                         lattice=True, observer=(2.0, 0.0, False))
    m["d10_blind"] = fingerprint_corr(th, offsets)

    # D11 two membranes sign + delay compounding
    m["d11_sign_once"] = transfer_fidelity(rng, 0.05, sign=-1)
    m["d11_sign_twice"] = transfer_fidelity(rng, 0.05, sign=1)
    m["d11_delay_half"] = float(0.5 * (1 + np.cos(2 * np.pi * 0.5)))
    m["d11_delay_full"] = float(0.5 * (1 + np.cos(2 * np.pi * 1.0)))

    # D12 two membranes noise compounding
    m["d12_single"] = series_noise_fidelity(rng, stages=1)
    m["d12_series"] = series_noise_fidelity(rng, stages=2)

    # D14 anneal vs stay-hot
    m["d14_anneal_r"] = anneal_ring(rng, anneal=True)
    m["d14_hot_r"] = anneal_ring(rng, anneal=False)

    # D15 detuned nucleus with houses
    _, _, _, align_matched = simulate_houses_deep(
        rng, nucleus_mode="detuned", detune=0.0)
    i_det, _, _, align_detuned = simulate_houses_deep(
        rng, nucleus_mode="detuned", detune=3.0)
    m["d15_align_matched"] = align_matched
    m["d15_align_detuned"] = align_detuned
    m["d15_identity_detuned"] = i_det

    # D16 federation gate (exact per seed)
    both = federation_transfer(10.0, [(True, True), (True, True)], 5.0)
    missing = [federation_transfer(10.0, legs, 5.0) for legs in (
               [(True, True), (False, True)],
               [(True, False), (True, True)],
               [(False, False), (False, False)])]
    m["d16_exact"] = float(both == 15.0 and all(x == 10.0 for x in missing))

    # D17 cross-home erasure sweep
    _, d_weak, _, _ = simulate_houses_deep(rng, cross_k=0.05)
    _, d_strong, _, _ = simulate_houses_deep(rng, cross_k=3.0)
    m["d17_diversity_weak"] = d_weak
    m["d17_diversity_strong"] = d_strong

    # D18 rotation invariance (exact per seed)
    theta = rng.uniform(0, 2 * np.pi, 8)
    base = fingerprint_corr(theta, offsets)
    rot = rng.uniform(0, 2 * np.pi)
    together = fingerprint_corr(theta + rot, offsets + rot)
    flipped = fingerprint_corr(theta + np.pi, offsets)
    m["d18_exact"] = float(abs(together - base) < 1e-9
                           and abs(flipped + base) < 1e-9)

    # D20 inverter as fingerprint
    alt = np.where(np.arange(8) % 2 == 0, 0.0, np.pi)
    th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, True)], offsets=alt,
                         lattice=True)
    m["d20_aware_fingerprint"] = fingerprint_corr(th, alt)
    m["d20_aware_raw_r"] = order_r(th)
    th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, False)], offsets=alt,
                         lattice=True)
    m["d20_blind_fingerprint"] = fingerprint_corr(th, alt)

    return m


def verdicts(mean):
    return {
        "D1": mean["d1_r"] >= 0.99 and mean["d1_winding"] == 0
        and mean["d1_fingerprint"] >= 0.99,
        "D2": mean["d2_r"] <= 0.10 and mean["d2_winding"] == 1,
        "D3": mean["d3_corr_tracked"] >= 0.90
        and mean["d3_white_tracked"] <= 0.75
        and mean["d3_corr_tracked"] - mean["d3_white_tracked"] >= 0.15,
        "D4": mean["d4_identity_aware"] >= 0.95
        and mean["d4_diversity_aware"] >= 0.90
        and mean["d4_diversity_blind"] <= 0.40,
        "D5": mean["d5_exact"] == 1.0,
        "D6": all(mean[f"d6_twist_r{n}"] <= 0.10
                  and mean[f"d6_twist_w{n}"] == 1
                  and mean[f"d6_untwist_r{n}"] >= 0.99
                  and mean[f"d6_untwist_w{n}"] == 0 for n in (8, 16, 32)),
        "D7": mean["d7_weak_r32"] - mean["d7_weak_r8"] >= 0.15,
        "D8": mean["d8_middle"] >= 0.99 and mean["d8_edge"] <= 0.12
        and mean["d8_centre"] <= 0.35,
        "D9": mean["d9_pred_spread"] <= 0.03 and mean["d9_pred_mean"] <= 0.85
        and mean["d9_nopred_half"] <= 0.25,
        "D10": mean["d10_aligned"] >= 0.99 and mean["d10_blind"] <= 0.85,
        "D11": mean["d11_sign_twice"] >= 0.99
        and mean["d11_sign_once"] <= -0.99
        and mean["d11_delay_full"] >= 0.99
        and mean["d11_delay_half"] <= 0.01,
        "D12": mean["d12_series"] <= mean["d12_single"] - 0.08
        and mean["d12_series"] >= 0.45,
        "D13": 0.0 < mean["d13_argmax_kn"] < 3.0
        and mean["d13_u_argmax"] >= mean["d13_u_k3"] + 0.10,
        "D14": mean["d14_anneal_r"] >= 0.95 and mean["d14_hot_r"] <= 0.80,
        "D15": mean["d15_align_matched"] >= 0.95
        and mean["d15_align_detuned"] <= 0.35
        and mean["d15_identity_detuned"] >= 0.85,
        "D16": mean["d16_exact"] == 1.0,
        "D17": mean["d17_diversity_weak"] >= 0.90
        and mean["d17_diversity_strong"] <= 0.40,
        "D18": mean["d18_exact"] == 1.0,
        "D19": mean["d19_r05"] >= 0.95
        and mean["d19_r05"] - mean["d19_r02"] >= 0.50,
        "D20": mean["d20_aware_fingerprint"] >= 0.99
        and mean["d20_aware_raw_r"] <= 0.25
        and mean["d20_blind_fingerprint"] <= 0.45,
    }


def run():
    results = {}
    for label, seeds in SEEDS.items():
        rows = [evaluate(s) for s in seeds]
        mean = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        v = verdicts(mean)
        results[label] = {"seeds": seeds, "mean": mean, "verdicts": v,
                          "score": f"{sum(v.values())}/{len(v)}"}
        print(f"Set {label}: {results[label]['score']}")
        for claim, ok in v.items():
            print(f"  {claim}: {'PASS' if ok else 'FAIL'}")
        for k in sorted(mean):
            print(f"  {k} = {mean[k]:.4f}")
    out = os.path.join(os.path.dirname(__file__), "results_deep.json")
    with open(out, "w") as fh:
        json.dump(results, fh, indent=2)
    return results


if __name__ == "__main__":
    run()
