"""P5, Chapter 11, fig:pes-rearranges. The electrons that stay behind move closer, and the model leaves this out."""

import math

from _p5 import GREY, LOST, STRUT, WRONG, electron, page, says, tint

from chb.figlib import FULL, figure


def cloud(c, x, y, r, deep, n=8):
    """A nucleus with one or two deep electrons and n outer ones on a circle of the radius r."""
    c.circle((x, y), r + 0.22, color="light", width=0.8, fill=tint(LOST, 0.87))
    c.circle((x, y), 0.34, color=GREY, width=0.8, fill=tint(LOST, 0.6))
    c.circle((x, y), 0.1, color="ink", width=0.5, fill="ink")
    for k in range(n):
        a = math.tau * k / n + 0.2
        electron(c, x + r * math.cos(a), y + r * math.sin(a), 0.1)
    electron(c, x - 0.24, y, 0.09)
    if deep == 2:
        electron(c, x + 0.24, y, 0.09)
    else:
        c.circle((x + 0.24, y), 0.09, color=WRONG, width=1.0, fill="white")


@figure("p5-11-what-is-left-rearranges", size=(FULL, 2.9), kind="drawing",
        alt="Three sketches of a neon atom. Left, ten electrons. Middle, one deep electron is gone and the others keep their places, and the level of this ion is at 892 "
            "electronvolts. Right, the others have moved closer, and the level is lower, at 870 electronvolts.")
def rearranges(c):
    page(c, FULL, 2.9)
    for x, r, deep, words in ((2.0, 1.15, 2, "before"), (6.7, 1.15, 1, "the others stay"), (11.4, 0.92, 1, "the others move closer")):
        cloud(c, x, 5.05, r, deep)
        c.text((x, 6.95), STRUT + words)
    base = 0.5
    c.segment((0.9, base), (3.1, base), width=1.8)
    c.text((2.0, base), STRUT + "neon atom, 0", pos="above")
    c.segment((5.6, 3.05), (7.8, 3.05), width=1.8, dash="dashed")
    c.text((6.7, 2.95), STRUT + "model, 892 eV", pos="below")
    c.segment((10.3, 2.35), (12.5, 2.35), width=1.8)
    c.text((11.4, 2.25), STRUT + "measured, 870 eV", pos="below")
    c.segment((7.9, 3.05), (12.4, 3.05), color="light", width=0.8, dash="dashed")
    c.arrow((12.2, 3.05), (12.2, 2.4), color=LOST, width=1.4)
    c.text((12.3, 2.75), STRUT + "22 eV", pos="right", color=LOST)
    c.segment((3.2, base), (12.5, base), color="light", width=0.8, dash="dashed")
    says(c, 13.3, 0.2, "drawn, not to scale")
