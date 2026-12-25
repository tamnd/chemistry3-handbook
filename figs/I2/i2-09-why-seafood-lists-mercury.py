"""I2, Chapter 9, fig:hsb-fish. Mercury(II) between two sulfur atoms of a protein, a model, and the open questions."""

import math

from _i2_09 import DISC, METAL, STRUT, SULFUR, page, tint

from chb.figlib import FULL, figure


@figure("i2-09-why-seafood-lists-mercury", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Left a folded band, a piece of a protein, with two sulfur atoms that hold a mercury ion between them. Right a list: known here, it holds sulfur firmly. Not known here: "
            "how much is in the fish, in which form it is, how long it stays, what it does.")
def fish(c):
    page(c, FULL, 2.1)
    band = [(0.5 + 5.2 * t / 80, 3.55 + 0.45 * math.sin(t / 80 * 4 * math.pi) - 1.25 * math.exp(-((t - 14) / 9) ** 2) - 1.25 * math.exp(-((t - 66) / 9) ** 2)) for t in range(81)]
    c.path(band, color="light", width=7.0)
    c.path(band, color="muted", width=1.0)
    a, b, hg = (2.05, 1.5), (4.15, 1.5), (3.1, 1.5)
    for s, k in ((a, 19), (b, 61)):
        c.segment(s, band[k], width=1.4)
        c.segment(s, hg, width=1.6)
        c.circle(s, 0.34, fill=tint(SULFUR, 0.6), color=SULFUR, width=1.1)
        c.label(s, r"\mathrm{S}", pos="center", gap=0)
    c.circle(hg, 0.4, fill=DISC, color=METAL, width=1.2)
    c.label(hg, r"\mathrm{Hg}", pos="center", gap=0)
    c.text((3.1, 4.75), STRUT + "a piece of a protein", gap=0, color="mutedtext")
    c.text((3.1, 0.55), STRUT + "a model; mercury is poisonous", gap=0, color="mutedtext")
    c.segment((6.5, 0.3), (6.5, 5.0), color="light", width=0.9)
    c.text((6.9, 4.65), STRUT + r"\textbf{this chapter can tell}", pos="right", gap=0)
    c.text((6.9, 4.12), STRUT + "it holds sulfur firmly", pos="right", gap=0)
    c.text((6.9, 3.2), STRUT + r"\textbf{this chapter cannot tell}", pos="right", gap=0)
    for k, s in enumerate(("how much is in the fish", "in which form it is there", "how long it stays", "what it does in the body")):
        c.text((6.9, 2.67 - 0.5 * k), STRUT + s, pos="right", gap=0)
