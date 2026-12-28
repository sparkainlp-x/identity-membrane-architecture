# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for the deep round (make100 V3). Pytest-compatible."""
import numpy as np

from membrane_deep import (
    NonceGate,
    federation_transfer,
    fingerprint_corr,
    fingerprint_offsets,
    jitter_spectrum_transfer,
    order_r,
    simulate_ring_n,
    winding,
)


def test_two_nuclei_conflict_cancels():
    rng = np.random.default_rng(1)
    th = simulate_ring_n(rng, nuclei=[(1.5, 0.0, True), (1.5, np.pi, True)])
    assert order_r(th) <= 0.10 and winding(th) == 1


def test_two_nuclei_agreement_untwists():
    rng = np.random.default_rng(2)
    th = simulate_ring_n(rng, nuclei=[(0.75, 0.0, True), (0.75, 0.0, True)])
    assert order_r(th) >= 0.99 and winding(th) == 0


def test_jitter_spectrum_tracking():
    rng = np.random.default_rng(3)
    corr = jitter_spectrum_transfer(rng, rho=0.9)
    white = jitter_spectrum_transfer(rng, rho=0.0)
    assert corr > white + 0.15


def test_gate_replay_and_revocation_exact_zero():
    gate = NonceGate(state=0.0)
    assert gate.transfer("a", True, True, 0.1, 5.0, "n1") == 5.0
    assert gate.transfer("a", True, True, 0.99, 5.0, "n1") == 0.0
    gate.revoke("a")
    assert gate.transfer("a", True, True, 0.99, 5.0, "n2") == 0.0
    assert gate.state == 5.0


def test_federation_both_legs_required():
    assert federation_transfer(0.0, [(True, True), (True, True)], 5.0) == 5.0
    assert federation_transfer(0.0, [(True, True), (True, False)], 5.0) == 0.0


def test_rotation_invariance_exact():
    rng = np.random.default_rng(4)
    theta = rng.uniform(0, 2 * np.pi, 8)
    offsets = fingerprint_offsets(8)
    base = fingerprint_corr(theta, offsets)
    assert abs(fingerprint_corr(theta + 1.3, offsets + 1.3) - base) < 1e-9
    assert abs(fingerprint_corr(theta + np.pi, offsets) + base) < 1e-9


def test_scaling_untwist_n32():
    rng = np.random.default_rng(5)
    th = simulate_ring_n(rng, n=32, nuclei=[(1.5, 0.0, True)])
    assert order_r(th) >= 0.99 and winding(th) == 0


if __name__ == "__main__":
    for name, fn in sorted(vars().items()):
        if name.startswith("test_"):
            fn()
            print(f"{name}: ok")
