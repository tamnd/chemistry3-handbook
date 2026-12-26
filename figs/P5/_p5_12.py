"""Shared by the figures of P5, Chapter 12: a machine with one moving mirror, computed from its light to its spectrum.

    light(gas=True, room=0.0)          the light behind the plate at the wavenumbers GRID, the brightest place of the lamp is 1
    raw = signal(light())              the raw signal at the places k * STEP of the difference of the ways, the whole of one side
    nu, s = spectrum(raw, 8192)        the way back from the first 8192 points; end="hard", "hann" or "triangle"
    nu, a = absorbance(n)              the ratio of two such spectra as an absorbance

The places of hydrogen chloride are measured (Table B of the plan, plyler1960). The strengths are calculated for 298 K, the lines
are given the width WIDTH, and the lamp is a glowing rod of 1300 K behind a window that we drew. No machine made these signals.
"""

import math

import numpy as np
from _p5_numbers import HCL_P, HCL_R, ROOM, band, crowd, from_lines, heat

LASER = 15798.0                             # the red line of the ruler in a vacuum, 1/cm
STEP = 1 / LASER                            # cm: one point for each wave of the red light
ALL, HALF, EIGHTH = 65536, 32768, 8192      # points on one side of the middle
WIDTH, TOP = 0.15, 1.0                      # 1/cm, and the absorbance of the highest line of HCl for a perfect machine
_FINE = 2 ** 20
GRID = np.arange(_FINE // 2 + 1) * LASER / _FINE


def lamp(nu):
    """The curve of the empty machine without the air of the room: a glowing rod, the plate, the detector. The top is 1."""
    nu = np.asarray(nu, float)
    glow = nu ** 3 / np.expm1(np.maximum(nu, 1e-3) / heat(1300.0))
    ends = 1 / (1 + np.exp(-(nu - 620) / 45)) / (1 + np.exp((nu - 4300) / 260))
    return glow * ends / 1.0


_most = lamp(np.linspace(500, 5000, 9001)).max()


def hcl():
    """The lines of hydrogen chloride: (letter, J, twin, place, height). The twin is 0 for chlorine 35 and 1 for chlorine 37."""
    out = []
    for twin, share in ((0, 0.7576), (1, 0.2424)):
        origin, b0, b1, d, _ = from_lines(twin)
        for letter, j, place, strength in band(origin, b0, b1, ROOM, d):
            table = HCL_R if letter == "R" else HCL_P
            k = j if letter == "R" else j - 1
            place = table[k][twin] if k < len(table) else place
            if strength > 0.002:
                out.append((letter, j, twin, place, strength * share / 0.7576))
    return out


def lines_to_curve(lines, width):
    """The absorbance of a list of (place, height) on GRID, each line with the shape of Lorentz."""
    a = np.zeros_like(GRID)
    dx = GRID[1]
    for place, height in lines:
        i, j = max(0, int((place - 60) / dx)), min(len(GRID), int((place + 60) / dx))
        a[i:j] += height / (1 + (2 * (GRID[i:j] - place) / width) ** 2)
    return a


def hcl_curve():
    return TOP * lines_to_curve([(p, h) for *_, p, h in hcl()], WIDTH)


# ---------------------------------------------------------------------------------------------- the air of the room
def _water():
    """Three bands of water vapour from the shape of the molecule: (place, height). The levels are those of a rigid molecule with
    95.7 pm and 104.5 degrees in both states, so a place may be wrong by some wavenumbers. The heights of the bands are chosen."""
    mh, mo, r, half = 1.00783, 15.99491, 0.957, math.radians(52.25)
    m = 2 * mh + mo
    x, y = r * math.sin(half), r * math.cos(half)
    ia, ib = 2 * mh * mo / m * y * y, 2 * mh * x * x                      # u square angstrom: axis a along H...H, axis b through O
    a, b, c = (16.857629 / i for i in (ia, ib, ia + ib))
    states = []
    for j in range(12):
        n = 2 * j + 1
        k = np.arange(-j, j + 1)
        h = np.diag((b + c) / 2 * (j * (j + 1) - k ** 2) + a * k ** 2)
        for i in range(n - 2):
            f = math.sqrt((j * (j + 1) - k[i] * (k[i] + 1)) * (j * (j + 1) - (k[i] + 1) * (k[i] + 2)))
            h[i, i + 2] = h[i + 2, i] = (b - c) / 4 * f
        e, v = np.linalg.eigh(h)
        states.append((e, v))

    def three_j(j1, k1, q, j2, k2):
        """The Clebsch-Gordan number of (j1 k1, 1 q | j2 k2)."""
        if k1 + q != k2 or abs(k2) > j2:
            return 0.0
        if j2 == j1 + 1:
            return (math.sqrt((j1 - k1 + 1) * (j1 + k1 + 1) / ((2 * j1 + 1) * (j1 + 1))) if q == 0
                    else math.sqrt((j1 + q * k1 + 1) * (j1 + q * k1 + 2) / ((2 * j1 + 1) * (2 * j1 + 2))))
        if j2 == j1:
            if j1 == 0:
                return 0.0
            return k1 / math.sqrt(j1 * (j1 + 1)) if q == 0 else -q * math.sqrt((j1 - q * k1) * (j1 + q * k1 + 1) / (2 * j1 * (j1 + 1)))
        return (-math.sqrt((j1 - k1) * (j1 + k1) / (j1 * (2 * j1 + 1))) if q == 0
                else math.sqrt((j1 - q * k1 - 1) * (j1 - q * k1) / (2 * j1 * (2 * j1 + 1))))

    out = []
    for origin, axis, height in ((1594.6, "b", 1.0), (3755.8, "a", 0.9), (3656.7, "b", 0.08)):
        lines = []
        for j1, (e1, v1) in enumerate(states):
            for j2 in range(max(0, j1 - 1), min(len(states), j1 + 2)):
                e2, v2 = states[j2]
                move = np.zeros((2 * j2 + 1, 2 * j1 + 1))
                for i1, k1 in enumerate(range(-j1, j1 + 1)):
                    for q in ((0,) if axis == "a" else (-1, 1)):
                        if abs(k1 + q) <= j2:
                            f = 1.0 if axis == "a" else -q / math.sqrt(2)
                            move[k1 + q + j2, i1] += f * three_j(j1, k1, q, j2, k1 + q)
                size = (v2.T @ move @ v1) ** 2
                for i1 in range(2 * j1 + 1):
                    # the two hydrogen nuclei: levels that keep their sign under a half turn about b weigh 1, the others 3
                    for i2 in range(2 * j2 + 1):
                        if size[i2, i1] > 1e-4:
                            lines.append((origin + e2[i2] - e1[i1], (2 * j1 + 1) * size[i2, i1] * math.exp(-e1[i1] / heat()), j1, i1))
        most = max(s for _, s, *_ in lines)
        for place, s, j1, i1 in lines:
            weight = 3 if _odd(states, j1, i1) else 1
            out.append((place, height * s / most * weight / 3))
    return [(p, h) for p, h in out if h > 0.004]


def _odd(states, j, i):
    """Whether a level of water belongs to the three common states of the two hydrogen nuclei: Ka + Kc is odd."""
    # the levels of one J in rising order are Ka Kc = 0 J, 1 J, 1 J-1, 2 J-1, 2 J-2 and so on
    ka, kc = (i + 1) // 2, j - i // 2
    return (ka + kc) % 2 == 1


def _carbon_dioxide():
    """The two strong bands of carbon dioxide from one constant for all states, 0.390 1/cm: (place, height)."""
    b, out = 0.390, []
    share = crowd(b)
    for origin, height, needle in ((2349.1, 1.0, False), (667.4, 0.7, True)):
        for j in range(0, 70, 2):
            for up, part in ((j + 1, (j + 1) / (2 * j + 1)), (j - 1, j / (2 * j + 1))):
                if up >= 0:
                    out.append((origin + b * (up * (up + 1) - j * (j + 1)), height * share[j] / max(share) * part * (0.5 if needle else 1)))
            if needle and j:
                out.append((origin - 0.0004 * j * (j + 1), height * share[j] / max(share) * 0.5))
    return out


def room_curve(water=1.0, co2=1.0):
    """The absorbance of the air of the room, for lines as wide as at normal pressure, 0.15 1/cm."""
    a = np.zeros_like(GRID)
    if water:
        a += water * lines_to_curve(_water(), 0.15)
    if co2:
        a += co2 * lines_to_curve(_carbon_dioxide(), 0.15)
    return a


# ---------------------------------------------------------------------------------------------- light, signal and the way back
def light(gas=True, water=0.0, co2=0.0, strength=1.0):
    s = lamp(GRID) / _most
    a = strength * hcl_curve() if gas else 0
    if water or co2:
        a = a + room_curve(water, co2)
    return s * 10 ** (-a)


_whole = lamp(GRID) / _most
_SPIKE = 2 * _whole.sum() - _whole[0] - _whole[-1]


def signal(s):
    """The changing part of what the detector writes, for the places k * STEP with k = 0, 1, 2 and so on. The spike of the empty machine is 1."""
    return np.fft.irfft(s, _FINE)[:ALL + 1] * _FINE / _SPIKE


def weights(n, end="hann"):
    k = np.arange(n)
    if end == "hard":
        return np.ones(n)
    if end == "triangle":
        return 1 - k / n
    return 0.5 + 0.5 * np.cos(math.pi * k / n)


def spectrum(raw, n=ALL, end="hann", zeros=8):
    """The way back: the first n points, both sides, with a soft or a hard end. The list is filled up with zeros, so that the curve is smooth."""
    size = 2 * n * zeros
    y = np.zeros(size)
    y[:n] = raw[:n] * weights(n, end)
    y[size - n + 1:] = y[1:n][::-1]
    return np.arange(size // 2 + 1) * LASER / size, np.fft.rfft(y).real


def absorbance(n=ALL, end="hann", zeros=8, with_gas=None, empty=None):
    with_gas = signal(light(True)) if with_gas is None else with_gas
    empty = signal(light(False)) if empty is None else empty
    nu, a = spectrum(with_gas, n, end, zeros)
    _, b = spectrum(empty, n, end, zeros)
    good = b > 0.01 * b.max()
    return nu, np.where(good, -np.log10(np.maximum(a, 1e-9) / np.where(good, b, 1)), 0)


def pairs(x, y, every=1):
    """Two lists of numbers as points for a line."""
    return [(float(a), float(b)) for a, b in zip(x[::every], y[::every], strict=True)]


def way(k):
    """The places k * STEP in cm."""
    return np.asarray(k, float) * STEP


def cut(nu, y, low, high):
    """The part of a curve between two wavenumbers, as a list of points."""
    i, j = np.searchsorted(nu, (low, high))
    return list(zip(nu[i:j].tolist(), y[i:j].tolist(), strict=True))
