# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""One classical toy engine for the identity-membrane architecture.

Eight lights in a ring, a ninth at the centre. The centre does not command,
it proposes agreement. This module measures that architecture's eight laws
in a single engine: identity houses, middle inverter (+,-,+), timing /
delay / jitter, dual identity+consent gate, fingerprint without erasure,
8-ring twist + 9th nucleus, interior optimum, sign = information.

Classical toy simulation only. An instrument to ask the consciousness
question cleanly; no claim about consciousness, brains, medicine, or
quantum mechanics. Synthetic signals, toy parameters, architectural
exact zeros where stated.
"""
import numpy as np

GOLDEN = 2.399963229728653  # golden angle, rad


def order_r(theta):
    """Kuramoto order parameter R = |mean exp(i theta)|."""
    return float(np.abs(np.mean(np.exp(1j * np.asarray(theta, dtype=float)))))


def winding(theta):
    """Integer winding number of phases around a ring."""
    d = np.diff(np.concatenate([theta, theta[:1]]))
    d = (d + np.pi) % (2 * np.pi) - np.pi
    return int(round(float(np.sum(d)) / (2 * np.pi)))


def pattern_match(signs, target):
    """Squared signed correlation of a sign pattern with its target."""
    s = np.asarray(signs, dtype=float).ravel()
    t = np.asarray(target, dtype=float).ravel()
    return float(np.mean(s * t) ** 2)


def sign_correlation(signs, target):
    s = np.asarray(signs, dtype=float).ravel()
    t = np.asarray(target, dtype=float).ravel()
    return float(np.mean(s * t))


def pulse_accumulation(tau_over_t, n=64, alternating=False):
    """Mean of cos(2 pi k tau/T); alternating multiplies by (-1)^k."""
    k = np.arange(n)
    vals = np.cos(2 * np.pi * k * tau_over_t)
    if alternating:
        vals = vals * (-1.0) ** k
    return float(np.mean(vals))


def transfer_with_delay(delay_frac, predictor=False):
    """Transfer I under feedback delay (fraction of period).

    I = (1 + cos(2 pi delay)) / 2. Half-period delay is an inverter.
    A predictor subtracts the known mean delay exactly.
    """
    eff = 0.0 if predictor else delay_frac
    return float(0.5 * (1.0 + np.cos(2 * np.pi * eff)))


def transfer_with_jitter(rng, jitter, predictor=True, samples=4000):
    """Transfer I under timing jitter; predictor removes mean delay only.

    Jitter is in time units; phase sigma = 0.5 * jitter. Predict the mean,
    suffer the variance.
    """
    mean_delay = 0.5  # half period, known
    phase = rng.normal(0.0, 0.5 * jitter, samples)
    if not predictor:
        phase = phase + 2 * np.pi * mean_delay
    return float(np.mean(0.5 * (1.0 + np.cos(phase))))


def dual_gate(state, identity_ok, consent, score, delta):
    """Identity AND consent gate. The score never gates, either direction.

    Forged identity or missing consent returns the state unchanged:
    delta exactly 0.0, architectural.
    """
    _ = score  # metric is read for reporting only, never for admission
    if identity_ok and consent:
        return state + delta
    return state


def fingerprint_offsets(n=8, rotation=0.0):
    """Non-arithmetic identity offsets (golden angle) plus rotation."""
    return GOLDEN * np.arange(n) + rotation


def fingerprint_corr(theta, offsets):
    """Signed fingerprint correlation Re mean exp(i(theta-offset))."""
    return float(np.mean(np.cos(np.asarray(theta) - np.asarray(offsets))))


def simulate_houses(rng, forced=False, steps=600, dt=0.05):
    """72 agents, 6 identity homes. Returns (identity I, diversity D, R).

    Normal arm: anchor to home centre + strong same-home + weak cross-home
    coupling. Forced arm: strong global coupling, no anchor (unity by
    erasure arm).
    """
    homes, per = 6, 12
    rotation = rng.uniform(0, 2 * np.pi)
    centres = 2 * np.pi * np.arange(homes) / homes + rotation
    home_of = np.repeat(np.arange(homes), per)
    theta = centres[home_of] + rng.normal(0, 0.3, homes * per)
    for _ in range(steps):
        if forced:
            psi = np.angle(np.mean(np.exp(1j * theta)))
            dtheta = 3.0 * np.sin(psi - theta)
        else:
            dtheta = 1.0 * np.sin(centres[home_of] - theta)
            for h in range(homes):
                mask = home_of == h
                psi_h = np.angle(np.mean(np.exp(1j * theta[mask])))
                dtheta[mask] += 1.5 * np.sin(psi_h - theta[mask])
            psi = np.angle(np.mean(np.exp(1j * theta)))
            dtheta += 0.05 * np.sin(psi - theta)
        theta = theta + dt * dtheta
    identity = float(np.mean(np.cos(theta - centres[home_of])))
    home_means = np.array([
        np.angle(np.mean(np.exp(1j * theta[home_of == h])))
        for h in range(homes)])
    diversity = 1.0 - order_r(home_means)
    return identity, diversity, order_r(theta)


def simulate_ring(rng, nucleus_k=0.0, offsets=None, blind=False,
                  steps=800, dt=0.05, neighbour_k=2.0, lattice=False):
    """Neighbour-only 8-ring from winding-1 twist, optional 9th nucleus.

    Nucleus coupling: Kn * sin(psi + offset_i - theta_i) when offset-aware,
    Kn * sin(psi - theta_i) when blind. With lattice=True (V2 mechanism),
    neighbours agree on lattice variables (theta_i - offset_i): agreement
    that respects identity. Returns final theta.
    """
    n = 8
    theta = 2 * np.pi * np.arange(n) / n + rng.normal(0, 0.01, n)
    if offsets is None:
        offsets = np.zeros(n)
    psi = 0.0
    for _ in range(steps):
        if lattice:
            phi = theta - offsets
            left = np.roll(phi, 1)
            right = np.roll(phi, -1)
            dtheta = neighbour_k * 0.5 * (np.sin(left - phi)
                                          + np.sin(right - phi))
        else:
            left = np.roll(theta, 1)
            right = np.roll(theta, -1)
            dtheta = neighbour_k * 0.5 * (np.sin(left - theta)
                                          + np.sin(right - theta))
        if nucleus_k > 0:
            target = psi if blind else psi + offsets
            dtheta = dtheta + nucleus_k * np.sin(target - theta)
        theta = theta + dt * dtheta
    return theta


def sync_r_vs_k(rng, ks, n=64, steps=500, dt=0.05):
    """Mean-field Kuramoto R(K) with frequency spread sigma=1."""
    omega = rng.normal(0, 1.0, n)
    out = []
    for k in ks:
        theta = rng.uniform(0, 2 * np.pi, n)
        for _ in range(steps):
            z = np.mean(np.exp(1j * theta))
            theta = theta + dt * (omega + k * np.imag(z * np.exp(-1j * theta)))
        out.append(order_r(theta))
    return out


def transfer_fidelity(rng, sigma, n=256, sign=-1):
    """Correlation of a sign pattern read out through Gaussian noise.

    sign=+1 correct readout, sign=-1 inverted readout. The sign is
    information: inverted fidelity is the negative, not a loss to zero.
    """
    pattern = rng.choice([-1.0, 1.0], size=n)
    readout = sign * pattern + rng.normal(0, sigma, n)
    return float(np.corrcoef(pattern, readout)[0, 1])
