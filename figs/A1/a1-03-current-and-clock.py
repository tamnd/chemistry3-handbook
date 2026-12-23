"""A1, Chapter 3, fig:std-current-and-clock. A current makes hydroxide from water, and the hydroxide takes the protons of a weighed salt."""

import math

from _a1_03 import SALT, STRUT, ammeter, clock, page, tint

from chb.figlib import FULL, figure

MASS, PURE, M, F, AMP = 0.5000, 0.999934, 204.22, 96485.0, 0.100
N = MASS * PURE / M
assert round(1000 * N, 3) == 2.448 and round(N * F) == 236 and round(N * F / AMP / 60) == 39


@figure("a1-03-current-and-clock", size=(FULL, 2.45), aspect="auto", kind="apparatus",
        alt="A vessel with a dissolved salt. A metal sheet dips into it, and beside it hydroxide ions form from water. A wall with small holes divides off the second "
            "electrode. Above stand an ammeter with 0.100 ampere and a clock with 39 minutes. Right: 236 coulombs, 2.448 millimoles of electrons and of protons.")
def coulometry(c):
    page(c, FULL, 2.45)
    x0, x1, y0, y1 = 0.5, 6.3, 0.35, 3.55
    c.polygon([(x0, y0), (x1, y0), (x1, 2.95), (x0, 2.95)], fill="#E8F2F7", color=None)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="#7C97A6", width=1.6)
    for k in range(9):
        c.segment((4.55, y0 + 0.06 + 0.36 * k), (4.55, y0 + 0.26 + 0.36 * k), color="#7C97A6", width=2.2)
    for x, y in ((1.35, 0.95), (5.45, 1.35)):
        c.polygon([(x - 0.07, y), (x + 0.07, y), (x + 0.07, 2.75), (x - 0.07, 2.75)], fill="#C3C9D0", color="ink", width=0.9)
        c.segment((x, 2.75), (x, 5.45), color="ink", width=1.1)
    c.segment((1.35, 5.45), (5.45, 5.45), color="ink", width=1.1)
    ammeter(c, 2.4, 5.45, 0.42)
    c.rounded_rect(3.35, 5.1, 4.75, 5.8, 0.08, fill="white", color="ink", width=1.0)
    c.text((4.05, 5.45), STRUT + "source")
    c.text((1.0, 4.4), "$\\mathrm{e^-}$")
    c.arrow((1.2, 4.75), (1.2, 4.0), color="#B45309", width=1.5)
    for k in range(4):
        y = 0.75 + 0.55 * k
        c.arrow((1.5, y + 0.1), (2.05, y + 0.1), color="#B45309", width=1.0)
        c.text((2.4, y + 0.1), "$\\mathrm{OH^-}$", color="#B45309")
    for x, y in ((3.55, 2.45), (3.8, 1.55), (3.45, 0.75)):
        c.circle((x, y), 0.25, n=30, fill=tint(SALT, 0.75), color=SALT, width=0.8)
        c.text((x, y), "$\\mathrm{H^+}$")
        c.arrow((2.78, y - 0.02), (x - 0.32, y), color="muted", width=0.9)
    clock(c, 7.6, 5.05, 0.62, hand=234)
    c.text((8.45, 5.05), STRUT + "39 minutes at 0.100 A", pos="right")
    for y, a, b in ((3.75, "the charge", "236 C"), (2.75, "divided by the Faraday constant", "2.448 mmol of electrons"), (1.75, "one electron, one hydroxide, one proton", "2.448 mmol of acid"),
                    (0.75, "with the mass and the molar mass", "the part that is salt")):
        c.text((7.0, y + 0.22), STRUT + a, pos="right", color="mutedtext")
        c.text((7.3, y - 0.22), STRUT + b, pos="right")
    for y in (3.3, 2.3, 1.3):
        c.arrow((6.95, y + 0.28), (6.95, y - 0.3), color="ink", width=1.0)
    assert math.isclose(39 * 60 * AMP, 234, abs_tol=1)
