"""Shared by the figures of F1, Chapter 10: the colours, and the computed signal of ethanol.

The places of the two groups (3.645 and 1.175 ppm), the frequency of the spectrometer, the fixed frequency and the sweep width
are those of the record bmse000297 of the Biological Magnetic Resonance Data Bank. The splitting of 7.1 Hz, the weights of the
lines and the time of fading are the model of the chapter. Nothing here is a measurement.
"""

import math

import numpy as np

FIRST = "#2F6690"        # the first tone, the first shadow; blue
SECOND = "#B3471B"       # the second tone, the second shadow; red-brown
SUM = "#0F6868"          # a sum; green
HEAVY = 1.7              # the width of an arrow of the text
TURN = 2 * math.pi

MHZ = 400.13             # one ppm in Hz
CARRIER = 1880.611       # the fixed frequency, Hz above 0 ppm
STEP = 1 / 4807.6923     # the time between two readings, s
READINGS = 16384
J = 7.1                  # the distance of two lines of a group, Hz
TAU = 0.5                # the time of fading, s
CH2, CH3 = round(3.645 * MHZ - CARRIER, 1), round(1.175 * MHZ - CARRIER, 1)
QUARTET = [(CH2 + J * k, 2 * w / 8) for k, w in ((-1.5, 1), (-0.5, 3), (0.5, 3), (1.5, 1))]
TRIPLET = [(CH3 + J * k, 3 * w / 4) for k, w in ((-1, 1), (0, 2), (1, 1))]
LINES = QUARTET + TRIPLET
assert (CH2, CH3) == (-422.1, -1410.5) and round(CH2 - CH3, 1) == 988.4 and round(CARRIER / MHZ, 3) == 4.700
assert round(STEP * 1e6, 1) == 208.0 and round(READINGS * STEP, 3) == 3.408
assert sum(a for _, a in QUARTET) == 2 and sum(a for _, a in TRIPLET) == 3


def hum(t, lines=LINES, tau=TAU):
    """The signal at the times t, as complex numbers."""
    t = np.asarray(t, float)
    return sum(a * np.exp(1j * TURN * f * t) for f, a in lines) * np.exp(-t / tau)


def line(nu, lines=LINES, tau=TAU):
    """The Fourier transform of the fading signal at the frequencies nu, from the formula."""
    nu = np.asarray(nu, float)
    return sum(a / (1 / tau + 1j * TURN * (nu - f)) for f, a in lines)


def ribbon(t, s, n):
    """The largest and the smallest value in each of n pieces, as one zigzag, for a curve whose swings are too close to draw."""
    xs, ys = [], []
    for a, b in zip(np.array_split(t, n), np.array_split(s, n), strict=True):
        i, j = sorted((int(np.argmax(b)), int(np.argmin(b))))
        xs += [a[i], a[j]]
        ys += [b[i], b[j]]
    return xs, ys


def span(c, p, q, words, pos="above", gap=3, color="ink"):
    """A double arrow from p to q with words at its middle."""
    c.arrow(p, q, both=True, color=color, width=0.7)
    c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), words, pos=pos, gap=gap, color=color)


# The formula and the sum over the readings give the same line heights.
_t = np.arange(READINGS) * STEP
assert all(abs(abs(np.sum(hum(_t) * np.exp(-1j * TURN * f * _t)) * STEP) - abs(line(f))) < 2e-2 for f, _ in LINES)
# The tones inside each group cancel after half of 1/J, and are in step again after 1/J.
assert abs(hum(0.5 / J, QUARTET)) < 1e-9 and abs(hum(0.5 / J, TRIPLET)) < 1e-9
assert round(0.5 / J, 3) == 0.070 and round(1 / J, 3) == 0.141 and round(MHZ * 1e6 / J / 1e6) == 56
