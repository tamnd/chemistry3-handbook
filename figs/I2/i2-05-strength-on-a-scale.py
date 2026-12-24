"""I2, Chapter 5, fig:hue-strength. Six measured strengths of bands over six powers of ten."""

import math

from _i2_05 import AIMS, GREY, page, tint
from chb.figlib import FULL, figure

BANDS = ((0.037, r"$\mathrm{[Mn(H_2O)_6]^{2+}}$", "0.037", 0), (4.8, r"$\mathrm{[Co(H_2O)_6]^{2+}}$", "4.8", 0), (10, r"$\mathrm{[Cu(H_2O)_6]^{2+}}$", "10", 1),
         (470, "Co(II), four", "470", 0), (2100, "S to Co(II)", "2100", 1), (4800, r"$\mathrm{[CrO_4]^{2-}}$", "4800", 2))


@figure("i2-05-strength-on-a-scale", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="A scale of the strength of a band from 0.01 to 100,000 with a factor of ten from mark to mark. Points: manganese(II) with six water 0.037, cobalt(II) with six water 4.8, copper(II) with "
            "six water 10, cobalt(II) with four neighbours in a protein 470, the jump of an electron from sulfur to cobalt 2100, chromate 4800. Coloured fields below say: a spin must turn, up to 1; "
            "a centre, up to 100; no centre, 100 to 1500; an electron jumps, 1000 and more.")
def strength_on_a_scale(c):
    page(c, FULL, 2.65)
    x = lambda v: 0.8 + 1.72 * (math.log10(v) + 2)
    for a, b, one, two, hue in ((0.01, 1, "a spin must turn", "up to 1", GREY), (1, 100, "a centre", "up to 100", "#0F6868"), (100, 1500, "no centre", "100 to 1500", "#B45309"),
                                (1500, 1e5, "an electron jumps", "1000 and more", AIMS)):
        c.polygon([(x(a) + 0.03, 0.35), (x(b) - 0.03, 0.35), (x(b) - 0.03, 1.5), (x(a) + 0.03, 1.5)], fill=tint(hue, 0.85), color=None, width=0)
        c.text(((x(a) + x(b)) / 2, 1.17), r"\strut " + one, gap=0, color=hue)
        c.text(((x(a) + x(b)) / 2, 0.68), r"\strut " + two, gap=0)
    c.segment((x(0.01), 2.3), (x(1e5) + 0.1, 2.3), width=1.2)
    for k, word in enumerate(("0.01", "0.1", "1", "10", "100", "1000", "10,000", "100,000")):
        at = x(10.0 ** (k - 2))
        c.segment((at, 2.3), (at, 2.18), width=0.9)
        c.text((at, 1.88), r"\strut " + word, gap=0)
    for v, words, number, step in BANDS:
        y = 3.25 + 1.0 * step
        c.segment((x(v), 2.3), (x(v), y - 0.1), color="muted", width=0.8)
        c.circle((x(v), 2.3), 0.1, fill="ink")
        side = {4.8: "left", 2100: "left", 10: "right", 4800: "right"}.get(v, "center")
        at = x(v) + {"center": 0.0, "left": 0.35, "right": -0.1}[side]
        c.text((at, y + 0.62), r"\strut " + words, pos=side, gap=0)
        c.text((at, y + 0.18), rf"\strut \textbf{{{number}}}", pos=side, gap=0)
    c.text((0.3, 6.35), r"\strut strength at the top of the band, in L/(mol cm)", pos="right", gap=0, color="muted")
