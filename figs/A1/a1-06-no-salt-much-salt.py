"""A1, Chapter 6, fig:act-crowd. The same ion in 0.01 and in 0.1 mol/L of salt, with the ring of the thickness. The moving
figure interactive/crowd-slider has the same rule for the places. Simulated."""

import math

from _a1_06 import MINUS, STRUT, chance, ion, page, panel, thickness

from chb.figlib import FULL, figure

HALF, DEEP, TOP = 5.0, 4.0, 0.5          # nm: half the side of the window, the depth of the slice; and the largest salt in mol/L


def crowd(i):
    """The ions in a slice of the liquid round the plus ion, as (x, y, sign). A line of numbers that jumps about gives the places;
    the first ones stand for every salt, and more of them come in with more salt. The sign follows the chances."""
    out, n, s = [], round(0.602214 * 2 * i * (2 * HALF) ** 2 * DEEP), 20261223
    for _ in range(n):
        u = []
        for _ in range(4):
            s = (s * 16807) % 2147483647
            u.append(s / 2147483647)
        x, y, z = HALF * (2 * u[0] - 1), HALF * (2 * u[1] - 1), DEEP * (u[2] - 0.5)
        r = math.sqrt(x * x + y * y + z * z)
        if r < 0.35 or math.hypot(x, y) < 0.3:
            continue
        a, b = chance(r, i, -1), chance(r, i, 1)
        out.append((x, y, -1 if u[3] < a / (a + b) else 1))
    return out


@figure("a1-06-no-salt-much-salt", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="Two square windows of ten nanometres with a plus ion in the middle. At 0.01 mol/L there are a few ions and a wide dashed ring at 3.0 nm, at 0.1 mol/L there are "
            "ten times more ions and a narrow ring at 0.96 nm.")
def salts(c):
    page(c, FULL, 2.8)
    k = 0.59
    for x0, i in ((3.3, 0.01), (10.1, 0.1)):
        y0 = 3.55
        panel(c, x0 - k * HALF, y0 - k * HALF, x0 + k * HALF, y0 + k * HALF, "muted", "#FAFAF9")
        c.circle((x0, y0), k * thickness(i), n=100, color=MINUS, width=1.3, dash="dashed", fill="#EEF3FD")
        for x, y, s in crowd(i):
            ion(c, x0 + k * x, y0 + k * y, s, 0.15, width=0.6)
        ion(c, x0, y0, 1, 0.21, width=1.8)
        c.text((x0, 6.8), STRUT + rf"{i:g} mol/L, ring at {thickness(i):.2g} nm")
    c.text((6.7, 0.25), STRUT + "each window is 10 nm wide", color="mutedtext")
