# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make100 V4 audit: gated observer / gated nucleus, seed sets G/H.

Claims E1..E6 frozen in PREREG_V4.md. V3 breaks D10/D15 kept forever.
"""
import json
import os

import numpy as np

from membrane_deep import (
    fingerprint_corr,
    fingerprint_offsets,
    simulate_houses_deep,
    simulate_ring_n,
)

SEEDS = {
    "G": list(range(2026123110, 2026123118)),
    "H": list(range(2026223110, 2026223118)),
}


def evaluate(seed):
    rng = np.random.default_rng(seed)
    m = {}
    offsets = fingerprint_offsets(8)

    def ring_fp(observer, consent=True):
        th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, True)],
                             offsets=offsets, lattice=True,
                             observer=observer, observer_consent=consent)
        return fingerprint_corr(th, offsets)

    m["e1_gated_blind_no_consent"] = ring_fp((8.0, 0.0, False), consent=False)
    m["e2_blind_consent_ko8"] = ring_fp((8.0, 0.0, False), consent=True)
    m["e3_aligned_consent_ko8"] = ring_fp((8.0, 0.0, True), consent=True)

    i_det, _, _, align_det = simulate_houses_deep(
        rng, nucleus_mode="detuned", detune=3.0, gated=True)
    m["e4_identity_gated_detuned"] = i_det
    m["e4_align_gated_detuned"] = align_det
    i_mat, _, _, align_mat = simulate_houses_deep(
        rng, nucleus_mode="detuned", detune=0.0, gated=True)
    m["e5_identity_gated_matched"] = i_mat
    m["e5_align_gated_matched"] = align_mat

    sweep = [ring_fp((ko, 0.0, False), consent=True)
             for ko in (1.0, 2.0, 4.0, 8.0)]
    for ko, fp in zip((1, 2, 4, 8), sweep):
        m[f"e6_fp_ko{ko}"] = fp
    m["e6_monotone"] = float(all(
        sweep[i + 1] <= sweep[i] + 0.01 for i in range(len(sweep) - 1)))
    return m


def verdicts(mean):
    return {
        "E1": mean["e1_gated_blind_no_consent"] >= 0.99,
        "E2": mean["e2_blind_consent_ko8"] <= 0.45,
        "E3": mean["e3_aligned_consent_ko8"] >= 0.99,
        "E4": mean["e4_identity_gated_detuned"] >= 0.90
        and mean["e4_align_gated_detuned"] <= 0.35,
        "E5": mean["e5_identity_gated_matched"] >= 0.95
        and mean["e5_align_gated_matched"] >= 0.95,
        "E6": mean["e6_monotone"] == 1.0 and mean["e6_fp_ko8"] <= 0.45,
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
    out = os.path.join(os.path.dirname(__file__), "results_v4.json")
    with open(out, "w") as fh:
        json.dump(results, fh, indent=2)
    return results


if __name__ == "__main__":
    run()
