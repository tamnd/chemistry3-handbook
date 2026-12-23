"""O1, Chapter 7, fig:hil-pass-drawn-with-dots. Hydroxide and chloromethane, the pass with dots, brackets and its sign, and the two products."""

from _o1_07 import page

from _o1 import CENTRE, IN, OUT
from chb.figlib import FULL, figure, molecules


def bonded(c, x, y, left, right):
    """Two groups with a bond between them, each (letters, colour)."""
    c.segment((x - 0.28, y), (x + 0.28, y), color="ink", width=0.9)
    c.label((x - 0.32, y), rf"\mathrm{{{left[0]}}}", pos="left", gap=1, color=left[1])
    c.label((x + 0.32, y), rf"\mathrm{{{right[0]}}}", pos="right", gap=1, color=right[1])


@figure("o1-07-pass-drawn-with-dots", size=(FULL, 1.9), kind="structure",
        alt="Hydroxide and chloromethane at the left, methanol and chloride at the right. Between them, in square brackets with a double dagger, a carbon atom with three "
            "whole bonds to hydrogen and two dotted bonds, to oxygen and to chlorine. Each end has half of the negative charge.")
def dots(c):
    page(c, FULL, 1.9)
    y = 2.7
    c.label((0.5, y), r"\mathrm{HO^-}", pos="center", color=IN)
    c.text((1.1, y), "+", pos="center")
    bonded(c, 2.6, y, ("H_3C", "ink"), ("Cl", OUT))
    molecules.reaction_arrow(c, (4.0, y), "->", 0.5)
    x = 6.65                                                      # the carbon atom of the pass
    c.label((x, y), r"\mathrm{C}", pos="center", color=CENTRE)
    for (dx, dy), (hx, hy) in zip(((0, 1), (-0.5, -0.75), (0.5, -0.75)), ((0, 1.0), (-0.62, -0.95), (0.62, -0.95)), strict=True):
        c.segment((x + 0.24 * dx, y + 0.24 * dy), (x + 0.78 * dx, y + 0.78 * dy), color="ink", width=0.9)
        c.label((x + hx, y + hy), r"\mathrm{H}", pos="center")
    for s, ink in ((-1, IN), (1, OUT)):
        c.segment((x + 0.25 * s, y), (x + 1.05 * s, y), color=ink, width=1.5, dash="dotted")
    c.label((x - 1.08, y), r"\mathrm{HO}", pos="left", gap=1, color=IN)
    c.label((x + 1.08, y), r"\mathrm{Cl}", pos="right", gap=1, color=OUT)
    c.label((x - 1.35, y + 0.38), r"-\frac{1}{2}", pos="above", gap=1, color=IN)
    c.label((x + 1.35, y + 0.38), r"-\frac{1}{2}", pos="above", gap=1, color=OUT)
    for s in (-1, 1):
        a = x + 1.95 * s
        c.path([(a - 0.18 * s, y + 1.4), (a, y + 1.4), (a, y - 1.35), (a - 0.18 * s, y - 1.35)], color="ink", width=1.0)
    c.label((x + 2.0, y + 1.4), r"\ddagger", pos="right", gap=2)
    molecules.reaction_arrow(c, (9.2, y), "->", 0.7)
    bonded(c, 11.0, y, ("HO", IN), ("CH_3", "ink"))
    c.text((12.3, y), "+", pos="center")
    c.label((13.0, y), r"\mathrm{Cl^-}", pos="center", color=OUT)
    for a, t in ((1.9, "valley: whole bonds"), (x, "pass: two half bonds"), (11.75, "valley")):
        c.text((a, 0.4), t, pos="center", color="mutedtext")
