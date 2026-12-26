"""F6, Chapter 8, fig:smo-size. The diameter of a molecule of air after Loschmidt, on a scale of tens."""

import math

from _f6_08 import FULL, GREY, INK, SOURCE, TODAY, arrow, canvas, figure, say

OWN, OLD, NOW = 8 * 0.000866 * 0.000140, 8 * 0.000866 * 0.000062, 0.0000005     # mm
assert f"{OWN:.8f}" == "0.00000097"
assert f"{OLD:.8f}" == "0.00000043"
at = lambda mm: 1.0 + 11.4 * (-1 - math.log10(mm)) / 6


@figure("f6-08-how-small-1865", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="A scale of lengths in millimetres from 0.1 to 0.0000001, where each step is ten times smaller. A hair is about 0.1. Far at the right stand 0.00000097, the value of Loschmidt, 0.00000043, with the older path of Maxwell, and between them the value of today, about 0.0000005.")
def size(c):
    canvas(c, FULL, 1.75)
    y = 2.0
    c.segment((at(0.1), y), (at(1e-7), y), color=INK, width=1.2)
    for k in range(1, 8):
        x = at(10.0 ** -k)
        c.segment((x, y - 0.1), (x, y + 0.1), color=INK, width=1.0)
        say(c, x, y - 0.35, f"{10.0 ** -k:.{k}f}", color=GREY, size="scriptsize")
        if k < 7:
            arrow(c, (x + 0.35, y - 0.75), (x + 1.55, y - 0.75), GREY, 0.8)
            say(c, x + 0.95, y - 1.05, r"$\div\,10$", color=GREY, size="scriptsize")
    say(c, 6.7, 0.35, "millimetres", color=GREY)
    c.circle((at(0.1), y), 0.1, color=INK, fill=INK)
    say(c, at(0.1) - 0.3, 2.65, "a hair: about 0.1", pos="right")
    for mm, colour, h, words in ((OWN, SOURCE, 0.95, "0.00000097: Loschmidt, 1865"), (NOW, TODAY, 1.75, "about 0.0000005: today"), (OLD, SOURCE, 0.0, "")):
        x = at(mm)
        if words:
            c.segment((x, y), (x, y + h), color=colour, width=1.0)
            say(c, x - 0.12, y + h, words, pos="left", color=colour)
        c.circle((x, y), 0.1, color=colour, fill="white" if colour == TODAY else colour, width=1.5)
    x = at(OLD)
    c.path([(x, y), (x + 0.35, y + 0.55)], color=SOURCE, width=1.0)
    say(c, x + 0.42, y + 1.25, ["0.00000043:", "with the older", "flight"], pos="right", color=SOURCE)
