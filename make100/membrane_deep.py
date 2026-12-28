# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Deep round (make100 V3) for the identity-membrane architecture.

Combines previous ideas in one classical toy engine: two nuclei
(agreement vs conflict), jitter spectrum, houses + nucleus, gate
attacks, scaling, inverter position, delay/jitter frontier, observer,
two membranes in series, energy-paid utility, anneal vs stay-hot,
detuned nucleus, federation gate, cross-home erasure, rotation
invariance, threshold sharpness, inverter as fingerprint.

Classical toy simulation only. An instrument to ask the consciousness
question cleanly; no claim about consciousness, brains, medicine, or
quantum mechanics. Bars frozen in PREREG_V3.md before this code.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from membrane import (  # noqa: E402
    fingerprint_corr,
    fingerprint_offsets,
    order_r,
    pattern_match,
    transfer_fidelity,
    winding,
)

__all__ = [
    "fingerprint_corr", "fingerprint_offsets", "order_r", "pattern_match",
    "transfer_fidelity", "winding", "simulate_ring_n", "simulate_houses_deep",
    "jitter_spectrum_transfer", "delay_jitter_transfer", "NonceGate",
    "federation_transfer", "anneal_ring", "series_noise_fidelity",
]


def simulate_ring_n(rng, n=8, nuclei=(), offsets=None, lattice=False,
                    observer=None, observer_consent=True,
                    steps=800, dt=0.05, neighbour_k=2.0):
    """Neighbour ring from winding-1 twist, generalised n and nuclei.

    nuclei: iterable of (kn, psi, aware). Aware target psi+offset_i,
    blind target psi. observer: (ko, psi, aware) or None; V4 gate:
    without consent the observer term is exactly zero, however strong.
    lattice=True: neighbours agree on (theta - offset).
    """
    theta = 2 * np.pi * np.arange(n) / n + rng.normal(0, 0.01, n)
    if offsets is None:
        offsets = np.zeros(n)
    offsets = np.asarray(offsets, dtype=float)
    for _ in range(steps):
        if lattice:
            phi = theta - offsets
            dtheta = neighbour_k * 0.5 * (
                np.sin(np.roll(phi, 1) - phi)
                + np.sin(np.roll(phi, -1) - phi))
        else:
            dtheta = neighbour_k * 0.5 * (
                np.sin(np.roll(theta, 1) - theta)
                + np.sin(np.roll(theta, -1) - theta))
        for kn, psi, aware in nuclei:
            target = psi + offsets if aware else psi
            dtheta = dtheta + kn * np.sin(target - theta)
        if observer is not None and observer_consent:
            ko, psi, aware = observer
            target = psi + offsets if aware else psi
            dtheta = dtheta + ko * np.sin(target - theta)
        theta = theta + dt * dtheta
    return theta


def simulate_houses_deep(rng, nucleus_mode=None, nucleus_k=3.0,
                         cross_k=0.05, detune=0.0, gated=False,
                         steps=600, dt=0.05):
    """72 agents, 6 identity homes, optional nucleus.

    nucleus_mode: None | "aware" (proposes each home centre) |
    "blind" (proposes one fixed global phase) | "detuned" (nucleus
    oscillator with frequency offset `detune`, Adler-coupled to the
    houses' lattice phase; alignment = final-window mean cos(phi)).
    Returns (identity, diversity, global R, nucleus alignment).
    """
    homes, per = 6, 12
    rotation = rng.uniform(0, 2 * np.pi)
    centres = 2 * np.pi * np.arange(homes) / homes + rotation
    home_of = np.repeat(np.arange(homes), per)
    theta = centres[home_of] + rng.normal(0, 0.3, homes * per)
    phi = 0.0
    align_window = []
    for step in range(steps):
        dtheta = 1.0 * np.sin(centres[home_of] - theta)
        for h in range(homes):
            mask = home_of == h
            psi_h = np.angle(np.mean(np.exp(1j * theta[mask])))
            dtheta[mask] += 1.5 * np.sin(psi_h - theta[mask])
        psi = np.angle(np.mean(np.exp(1j * theta)))
        dtheta += cross_k * np.sin(psi - theta)
        if nucleus_mode == "aware":
            dtheta += nucleus_k * np.sin(centres[home_of] - theta)
        elif nucleus_mode == "blind":
            dtheta += nucleus_k * np.sin(rotation - theta)
        elif nucleus_mode == "detuned":
            lattice_psi = np.angle(np.mean(
                np.exp(1j * (theta - centres[home_of]))))
            phi = phi + dt * (detune + 2.0 * np.sin(lattice_psi - phi))
            # V4 agreement gate: coupling admitted only while the
            # nucleus phase agrees with the lattice (cos(phi) > 0).
            if not gated or np.cos(phi) > 0:
                dtheta += 1.0 * np.sin(centres[home_of] + phi - theta)
            if step >= steps - 200:
                align_window.append(np.cos(phi))
        theta = theta + dt * dtheta
    identity = float(np.mean(np.cos(theta - centres[home_of])))
    home_means = np.array([
        np.angle(np.mean(np.exp(1j * theta[home_of == h])))
        for h in range(homes)])
    diversity = 1.0 - order_r(home_means)
    alignment = float(np.mean(align_window)) if align_window else 1.0
    return identity, diversity, order_r(theta), alignment


def jitter_spectrum_transfer(rng, rho, sigma=1.0, samples=8000):
    """Tracked transfer under AR1 phase jitter, marginal sigma fixed.

    Tracking predictor subtracts the previous error. White jitter
    (rho=0) is made worse by tracking; correlated jitter (rho=0.9)
    is largely repaired. Spectrum decides repairability.
    """
    z = rng.normal(0, 1.0, samples)
    err = np.empty(samples)
    err[0] = sigma * z[0]
    innov = sigma * np.sqrt(1.0 - rho ** 2)
    for t in range(1, samples):
        err[t] = rho * err[t - 1] + innov * z[t]
    residual = err[1:] - err[:-1]
    return float(np.mean(0.5 * (1.0 + np.cos(residual))))


def delay_jitter_transfer(rng, delay_frac, jitter_sigma=1.0,
                          predictor=True, samples=8000):
    """Transfer under mean delay + Gaussian phase jitter.

    Predictor removes the mean delay exactly; jitter floors the rest.
    """
    phase = rng.normal(0, jitter_sigma, samples)
    if not predictor:
        phase = phase + 2 * np.pi * delay_frac
    return float(np.mean(0.5 * (1.0 + np.cos(phase))))


class NonceGate:
    """Identity AND consent gate with replay / revocation protection.

    Score never gates. Replayed nonce, revoked identity, forged
    identity, or missing consent: delta exactly 0.0, architectural.
    """

    def __init__(self, state=0.0):
        self.state = float(state)
        self.used_nonces = set()
        self.revoked = set()

    def revoke(self, identity_id):
        self.revoked.add(identity_id)

    def transfer(self, identity_id, identity_ok, consent, score, delta,
                 nonce):
        _ = score  # reporting only, never admission
        if (not identity_ok or not consent or nonce in self.used_nonces
                or identity_id in self.revoked):
            return 0.0
        self.used_nonces.add(nonce)
        self.state += delta
        return float(delta)


def federation_transfer(state, legs, delta):
    """Two-membrane federation: both legs identity+consent or nothing.

    legs: iterable of (identity_ok, consent). Any missing leg returns
    the state unchanged, delta exactly 0.0.
    """
    if all(identity_ok and consent for identity_ok, consent in legs):
        return state + delta
    return state


def anneal_ring(rng, anneal=True, n=64, steps=800, dt=0.05, k=2.0,
                sigma_hot=2.0):
    """Mean-field ring, noise annealed sigma_hot -> 0 or stay-hot."""
    theta = rng.uniform(0, 2 * np.pi, n)
    for step in range(steps):
        sigma = sigma_hot * (1.0 - step / steps) if anneal else sigma_hot
        z = np.mean(np.exp(1j * theta))
        theta = theta + dt * k * np.imag(z * np.exp(-1j * theta)) \
            + sigma * np.sqrt(dt) * rng.normal(0, 1.0, n)
    return order_r(theta)


def series_noise_fidelity(rng, sigma=1.0, stages=2, n=4096):
    """Sign pattern through `stages` noisy membranes in series."""
    pattern = rng.choice([-1.0, 1.0], size=n)
    x = pattern.copy()
    for _ in range(stages):
        x = x + rng.normal(0, sigma, n)
    return float(np.corrcoef(pattern, x)[0, 1])
