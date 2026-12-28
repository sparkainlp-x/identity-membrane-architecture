# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make100 V2 audit: fresh seed sets C and D, lattice-aware mechanism.

Bars identical to PREREG.md; mechanism change frozen in PREREG_V2.md.
V1 break (C15) is kept forever in results.json / SUMMARY.md.
"""
import json

import numpy as np

from audit import evaluate, verdicts

SEEDS_V2 = {
    "C": list(range(2026122910, 2026122918)),
    "D": list(range(2026222910, 2026222918)),
}


def run():
    results = {}
    for label, seeds in SEEDS_V2.items():
        rows = [evaluate(s, lattice_aware=True) for s in seeds]
        mean = {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}
        v = verdicts(mean)
        results[label] = {"seeds": seeds, "mean": mean, "verdicts": v,
                          "score": f"{sum(v.values())}/{len(v)}"}
        print(f"Set {label}: {results[label]['score']}")
        for claim, ok in v.items():
            print(f"  {claim}: {'PASS' if ok else 'FAIL'}")
        for k in sorted(mean):
            print(f"  {k} = {mean[k]:.4f}")
    with open("results_v2.json", "w") as fh:
        json.dump(results, fh, indent=2)
    return results


if __name__ == "__main__":
    run()
