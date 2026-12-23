"""Shared by the figures of F1, Section 10.5 and its lab: the line of a record that is cut off, and the two short records."""

import numpy as np

from _f1_10 import LINES, TAU, TURN, hum


def cut_line(nu, length, lines=LINES, tau=TAU):
    """The Fourier transform at the frequencies nu, if the record stops after the given time."""
    nu, total = np.asarray(nu, float), 0
    for f, a in lines:
        q = 1 / tau + 1j * TURN * (nu - f)
        total = total + a * (1 - np.exp(-q * length)) / q
    return total


_t = np.linspace(0, 0.5, 200_001)
_y = np.exp((-1 / TAU + 1j * TURN * 1.3) * _t)
assert abs(np.sum((_y[1:] + _y[:-1]) / 2) * _t[1] - cut_line(0, 0.5, [(1.3, 1)])) < 1e-6


LAB_N = np.arange(8)
LAB_STEP, SECOND_STEP, SECOND_READINGS = 885e-6, 600e-6, 32
_s = hum(LAB_N * LAB_STEP)
LENGTHS, ANGLES = np.round(np.abs(_s), 2), np.round(np.degrees(np.angle(_s)))
ARROWS = LENGTHS * np.exp(1j * np.radians(ANGLES))


def turned(k):
    """The eight arrows of the lab table, turned for the runner with the number k."""
    return ARROWS * np.exp(-1j * TURN * k * LAB_N / 8)


def second_record(nu):
    """The length of the mean arrow of the second record at the frequencies nu."""
    t = np.arange(SECOND_READINGS) * SECOND_STEP
    s = hum(t)
    return np.array([abs(np.mean(s * np.exp(-1j * TURN * v * t))) for v in np.asarray(nu, float)])
