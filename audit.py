# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Preregistered audit V1: claims C1..C18, seed sets A and B.

Bars are frozen in PREREG.md (sha256 in SUMMARY.md). Breaks are kept
forever; a repair would be PREREG_V2 on fresh seeds, bars never moved.
"""
import json

import numpy as np

import membrane as m

SEEDS = {
    "A": list(range(2026122810, 2026122818)),
    "B": list(range(2026222810, 2026222818)),
}


def evaluate(seed, lattice_aware=False):
    rng = np.random.default_rng(seed)
    out = {}

    # C1 middle inverter (+,-,+) vs all-plus, squared pattern match
    target = np.array([[1, 1, 1], [-1, -1, -1], [1, 1, 1]], dtype=float)
    out["C1_match"] = m.pattern_match(target, target)
    out["C1_allplus"] = m.pattern_match(np.ones((3, 3)), target)

    # C2 position not count: half-ring flip vs full pattern
    ring_target = np.array([1, -1, 1, -1, 1, -1, 1, -1], dtype=float)
    half = ring_target.copy()
    half[:4] *= -1
    out["C2_half"] = abs(m.sign_correlation(half, ring_target))
    out["C2_full"] = m.sign_correlation(ring_target, ring_target)

    # C3/C4 timing and alternating inverter
    out["C3_full"] = m.pulse_accumulation(1.0)
    out["C3_half"] = abs(m.pulse_accumulation(0.5))
    out["C4_alt_half"] = m.pulse_accumulation(0.5, alternating=True)
    out["C4_alt_full"] = abs(m.pulse_accumulation(1.0, alternating=True))

    # C5 delay = inverter, predictor restores
    out["C5_nodelay"] = m.transfer_with_delay(0.0)
    out["C5_delay"] = m.transfer_with_delay(0.5)
    out["C5_pred"] = m.transfer_with_delay(0.5, predictor=True)

    # C6 jitter unfixable (predictor on mean delay)
    out["C6_jitter"] = m.transfer_with_jitter(rng, jitter=2.0)
    out["C6_nojitter"] = m.transfer_with_jitter(rng, jitter=0.0)

    # C7/C8 dual gate, metric never gates (exact, per seed)
    state = float(rng.normal())
    out["C7_forged_delta"] = abs(
        m.dual_gate(state, False, True, 0.99, 1.0) - state)
    out["C7_noconsent_delta"] = abs(
        m.dual_gate(state, True, False, 0.99, 1.0) - state)
    out["C8_highscore_rejected"] = float(
        m.dual_gate(state, True, False, 0.99, 1.0) == state)
    out["C8_lowscore_accepted"] = float(
        m.dual_gate(state, True, True, 0.10, 1.0) == state + 1.0)

    # C9/C10 fingerprint without collapse, wrong template
    rotation = rng.uniform(0, 2 * np.pi)
    offsets = m.fingerprint_offsets(8, rotation)
    theta = offsets + rng.normal(0, 0.01, 8)
    out["C9_lattice"] = m.fingerprint_corr(theta, offsets)
    out["C9_raw_r"] = m.order_r(theta)
    wrong = m.fingerprint_offsets(8, rng.uniform(0, 2 * np.pi))
    out["C10_wrong"] = m.fingerprint_corr(theta, wrong)

    # C11/C12 houses kept vs forced sync erasure
    ident, divers, glob = m.simulate_houses(rng, forced=False)
    out["C11_identity"], out["C11_diversity"], out["C11_global_r"] = (
        ident, divers, glob)
    f_ident, _, f_r = m.simulate_houses(rng, forced=True)
    out["C12_forced_r"], out["C12_forced_identity"] = f_r, f_ident

    # C13/C14 twist trapped, nucleus untwists (plain ring, offsets zero)
    trapped = m.simulate_ring(rng, nucleus_k=0.0)
    out["C13_r"] = m.order_r(trapped)
    out["C13_winding"] = float(m.winding(trapped))
    untwisted = m.simulate_ring(rng, nucleus_k=1.5)
    out["C14_r"] = m.order_r(untwisted)
    out["C14_winding"] = float(m.winding(untwisted))
    weak = m.simulate_ring(rng, nucleus_k=0.2)
    out["C14_weak_r"] = m.order_r(weak)

    # C15 blind nucleus erases fingerprint, offset-aware preserves
    blind = m.simulate_ring(rng, nucleus_k=1.5, offsets=offsets, blind=True)
    aware = m.simulate_ring(rng, nucleus_k=1.5, offsets=offsets, blind=False,
                            lattice=lattice_aware)
    out["C15_blind"] = m.fingerprint_corr(blind, offsets)
    out["C15_aware"] = m.fingerprint_corr(aware, offsets)

    # C16 interior optimum utility U(K) = R(K) - 0.08 K
    ks = [0, 0.25, 0.5, 1, 2, 4, 8]
    rs = m.sync_r_vs_k(rng, ks)
    utils = [r - 0.08 * k for r, k in zip(rs, ks)]
    out["C16_argmax_k"] = float(ks[int(np.argmax(utils))])
    out["C16_u_max"] = float(max(utils))
    out["C16_u_k8"] = float(utils[-1])

    # C17/C18 sign = information, transfer vs noise
    out["C17_correct"] = m.transfer_fidelity(rng, sigma=0.05, sign=+1)
    out["C17_flipped"] = m.transfer_fidelity(rng, sigma=0.05, sign=-1)
    out["C18_low"] = m.transfer_fidelity(rng, sigma=0.05, sign=+1)
    out["C18_high"] = m.transfer_fidelity(rng, sigma=2.8, sign=+1)
    return out


def verdicts(mean):
    """Bars frozen in PREREG.md. Returns dict claim -> bool."""
    return {
        "C1": mean["C1_match"] >= 0.999 and mean["C1_allplus"] <= 0.12
              and mean["C1_match"] - mean["C1_allplus"] >= 0.85,
        "C2": mean["C2_half"] <= 0.15 and mean["C2_full"] >= 0.99,
        "C3": mean["C3_full"] >= 0.99 and mean["C3_half"] <= 0.01,
        "C4": mean["C4_alt_half"] >= 0.99 and mean["C4_alt_full"] <= 0.01,
        "C5": mean["C5_nodelay"] - mean["C5_delay"] >= 0.25
              and abs(mean["C5_pred"] - mean["C5_nodelay"]) <= 0.01,
        "C6": mean["C6_jitter"] <= 0.85
              and mean["C6_nojitter"] - mean["C6_jitter"] >= 0.10,
        "C7": mean["C7_forged_delta"] == 0.0
              and mean["C7_noconsent_delta"] == 0.0,
        "C8": mean["C8_highscore_rejected"] == 1.0
              and mean["C8_lowscore_accepted"] == 1.0,
        "C9": mean["C9_lattice"] >= 0.99 and mean["C9_raw_r"] <= 0.25,
        "C10": mean["C10_wrong"] <= 0.45
               and mean["C9_lattice"] - mean["C10_wrong"] >= 0.5,
        "C11": mean["C11_identity"] >= 0.90 and mean["C11_diversity"] >= 0.90
               and mean["C11_global_r"] <= 0.30,
        "C12": mean["C12_forced_r"] >= 0.99
               and mean["C12_forced_identity"] <= 0.10,
        "C13": mean["C13_r"] <= 0.10 and mean["C13_winding"] == 1.0,
        "C14": mean["C14_r"] >= 0.99 and mean["C14_winding"] == 0.0
               and mean["C14_weak_r"] <= 0.60,
        "C15": mean["C15_blind"] <= 0.45 and mean["C15_aware"] >= 0.99,
        "C16": 0 < mean["C16_argmax_k"] < 8
               and mean["C16_u_max"] > mean["C16_u_k8"],
        "C17": mean["C17_correct"] >= 0.99 and mean["C17_flipped"] <= -0.99,
        "C18": mean["C18_low"] >= 0.95 and mean["C18_high"] <= 0.45
               and mean["C18_low"] - mean["C18_high"] >= 0.5,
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
    with open("results.json", "w") as fh:
        json.dump(results, fh, indent=2)
    return results


if __name__ == "__main__":
    run()
