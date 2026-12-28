# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for the identity-membrane engine (pytest-compatible, stdlib+numpy)."""
import numpy as np

import membrane as m


def test_middle_inverter():
    target = np.array([[1, 1, 1], [-1, -1, -1], [1, 1, 1]], dtype=float)
    assert m.pattern_match(target, target) == 1.0
    assert abs(m.pattern_match(np.ones((3, 3)), target) - 1 / 9) < 1e-12


def test_timing():
    assert m.pulse_accumulation(1.0) == 1.0
    assert abs(m.pulse_accumulation(0.5)) < 0.01
    assert m.pulse_accumulation(0.5, alternating=True) == 1.0


def test_delay_is_inverter():
    assert m.transfer_with_delay(0.0) == 1.0
    assert m.transfer_with_delay(0.5) == 0.0
    assert m.transfer_with_delay(0.5, predictor=True) == 1.0


def test_dual_gate_metric_never_gates():
    assert m.dual_gate(1.0, True, False, 0.99, 5.0) == 1.0
    assert m.dual_gate(1.0, False, True, 0.99, 5.0) == 1.0
    assert m.dual_gate(1.0, True, True, 0.10, 5.0) == 6.0


def test_fingerprint_without_collapse():
    offsets = m.fingerprint_offsets(8, rotation=0.7)
    assert m.fingerprint_corr(offsets, offsets) == 1.0
    assert m.order_r(offsets) <= 0.25


def test_twist_and_nucleus():
    rng = np.random.default_rng(2026122810)
    trapped = m.simulate_ring(rng, nucleus_k=0.0)
    assert m.winding(trapped) == 1
    assert m.order_r(trapped) <= 0.10
    rng = np.random.default_rng(2026122810)
    untwisted = m.simulate_ring(rng, nucleus_k=1.5)
    assert m.winding(untwisted) == 0
    assert m.order_r(untwisted) >= 0.99


def test_sign_is_information():
    rng = np.random.default_rng(2026222810)
    assert m.transfer_fidelity(rng, 0.05, sign=+1) >= 0.99
    rng = np.random.default_rng(2026222810)
    assert m.transfer_fidelity(rng, 0.05, sign=-1) <= -0.99


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"{name}: ok")
