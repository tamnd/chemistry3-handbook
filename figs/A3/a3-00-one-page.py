"""A3, front matter: four things from Volumes A1, A2 and F3 on one page."""

import math

from _a3_14 import (
    ANALYTE,
    BLANK,
    DISTURB,
    INK,
    METAL,
    WATER,
    model,
    page,
    rect,
    tint,
    words,
)
from chb.figlib import FULL, figure

LINE = [(1, 0.13), (2, 0.22), (3, 0.28), (4, 0.37)]        # concentration in mg/L and reading, a model


@figure("a3-00-one-page", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Four panels. Absorbance: light goes through three equal cups and becomes one tenth, one hundredth and one thousandth, while "
            "the absorbance is 1, 2 and 3. Line of standards: four dots and a straight line, an open circle for the blank, and the way "
            "from a reading across to the line and down to a concentration. Scatter: a bell with its middle and one standard deviation to "
            "each side, 68 percent between them. Spectrum: a hill over an axis of wavelength; the energy of a photon falls to the right "
            "and the wavenumber falls too.")
def one_page(c):
    page(c, FULL, 3.5)
    for x, y, head in ((0.1, 4.55, "Absorbance counts tenths"), (6.95, 4.55, "A line of standards"), (0.1, 0.1, "Scatter has a width"), (6.95, 0.1, "A spectrum has an axis")):
        rect(c, x, y, x + 6.5, y + 4.2, "white", METAL, 0.7)
        words(c, x + 0.2, y + 3.85, head, pos="right")
    # absorbance
    for k in range(3):
        x = 1.35 + 1.75 * k
        rect(c, x, 5.75, x + 0.8, 7.55, WATER, INK, 0.9)
        words(c, x + 0.4, 7.85, ("1", "2", "3")[k], ANALYTE)
    words(c, 6.45, 7.85, "$A$", ANALYTE, "left")
    for k, (t, wide) in enumerate((("1", 7.0), ("$1/10$", 4.0), ("$1/100$", 2.0), ("$1/1000$", 0.9))):
        a = 0.3 if k == 0 else 2.15 + 1.75 * (k - 1)
        b = 1.35 + 1.75 * k if k < 3 else 6.35
        c.segment((a + 0.03, 6.65), (b - 0.03, 6.65), color="#A16207", width=wide)
        words(c, (a + b) / 2, 5.35, t)
    words(c, 3.35, 4.85, "each cup takes nine tenths of what comes", "mutedtext")
    # line of standards
    fx, fy = (lambda v: 8.45 + 1.05 * v), (lambda v: 5.3 + 6.3 * v)
    c.path([(fx(0), fy(0.41)), (fx(0), fy(0)), (13.3, fy(0))], color=INK, width=0.9)
    slope = 0.078
    c.segment((fx(0), fy(0.055)), (fx(4.4), fy(0.055 + slope * 4.4)), color=INK, width=1.2)
    for a, b in LINE:
        c.circle((fx(a), fy(b)), 0.1, fill=ANALYTE, color=ANALYTE, width=0.6)
    c.circle((fx(0), fy(0.055)), 0.12, fill="white", color=BLANK, width=1.3)
    read = 0.055 + slope * 2.6
    c.path([(fx(0), fy(read)), (fx(2.6), fy(read)), (fx(2.6), fy(0) + 0.05)], color=DISTURB, width=1.1, dash="dashed")
    words(c, fx(0) - 0.12, fy(read), "reading", DISTURB, "left")
    words(c, fx(0) - 0.12, fy(0.055), "blank", BLANK, "left")
    words(c, fx(2.6), 4.95, "result", DISTURB)
    words(c, 13.3, 4.95, "mg/L", pos="left")
    model(c, 13.3, 8.4)
    # bell
    mid, s, base = 3.35, 1.0, 1.0
    bell = lambda v: base + 2.3 * math.exp(-v * v / 2)
    band = [(mid + s * v / 20, bell(v / 20)) for v in range(-20, 21)]
    c.polygon([(mid - s, base), *band, (mid + s, base)], fill=tint(ANALYTE, 0.8), color=None)
    c.path([(mid + s * v / 20, bell(v / 20)) for v in range(-58, 59)], color=INK, width=1.3)
    c.segment((0.35, base), (6.35, base), color=INK, width=0.9)
    c.segment((mid, 1.95), (mid, bell(0)), color=INK, width=0.8, dash="dashed")
    words(c, mid, 1.6, "68 %", ANALYTE)
    for a in (-1, 1):
        words(c, mid + a * s / 2 * 1.0, 0.72, "$s$", ANALYTE)
        c.segment((mid + a * s, base - 0.1), (mid + a * s, base + 0.1), color=INK, width=0.9)
    words(c, mid, 0.35, "readings of one thing", "mutedtext")
    words(c, 6.45, 2.9, "mean of $n$:", pos="left")
    words(c, 6.45, 2.45, r"$s/\sqrt{n}$", ANALYTE, "left")
    # spectrum
    c.path([(7.35, 3.3), (7.35, 1.55), (13.25, 1.55)], color=INK, width=0.9)
    c.path([(7.35 + 0.05 * k, 1.6 + 1.5 * math.exp(-(((7.35 + 0.05 * k) - 10.6) / 0.75) ** 2) + 0.45 * math.exp(-(((7.35 + 0.05 * k) - 8.3) / 0.5) ** 2)) for k in range(118)], color=ANALYTE, width=1.4)
    for t, x in (("400", 8.0), ("500", 9.7), ("600", 11.4), ("700", 13.1)):
        c.segment((x, 1.55), (x, 1.45), color=INK, width=0.9)
        words(c, x, 1.2, t)
    words(c, 13.3, 3.55, "wavelength in nm", pos="left")
    for y, t in ((0.78, "energy of a photon"), (0.38, "wavenumber")):
        c.arrow((13.25, y), (10.95, y), color="#A16207", width=1.1)
        words(c, 10.8, y, t, "#A16207", "left")
