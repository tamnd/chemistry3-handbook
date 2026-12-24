"""B1, Chapter 5, fig:fld-balance. Two large sums and the small rest for ribonuclease at 25 °C."""

import math

from _b1 import OILY, PROTEIN, STRUT, page, tint
from _b1_03 import bar, graph
from _b1_05 import COLD
from _b1_numbers import OILY_SURFACE, T25, R
from chb.figlib import FULL, figure


@figure("b1-05-small-balance", size=(FULL, 3.0), kind="graph",
        alt="A scale of Gibbs energy from minus 800 to plus 800 kilojoules per mole with three bars. Lost freedom of the chain, plus 710, to the right. Oily surface that is hidden, minus 690, to the left. Below them "
            "the measured rest, minus 42, a thin mark beside zero.")
def draw(c):
    page(c, FULL, 3.0)
    freedom = round(124 * R * T25 * math.log(10), -1)
    surface = round(69 * OILY_SURFACE, -1)
    assert (freedom, surface) == (710, -690)
    at = graph(c, 0.8, 1.35, 11.9, 5.3, (-850, 850), (0, 3), range(-800, 801, 400), (), "$\\Delta G$ in kJ/mol, from the open chain to the folded one",
               fx=lambda v: f"${v:+d}$" if v else "$0$")
    rows = ((freedom, 2.48, COLD, "freedom that the chain loses", "+710", "right"), (surface, 1.5, OILY, "oily surface that is hidden", "-690", "left"),
            (-42, 0.52, PROTEIN, "the rest, measured", "-42", "left"))
    for value, y, colour, words, number, side in rows:
        a, b = at(0, y - 0.24), at(value, y + 0.24)
        bar(c, min(a[0], b[0]), a[1], abs(b[0] - a[0]), b[1] - a[1], color=colour, fill=tint(colour, 0.55))
        m = (a[1] + b[1]) / 2
        if abs(value) > 100:
            c.text(((a[0] + b[0]) / 2, m), STRUT + words)
            c.text((b[0], m), f"${number}$", pos=side, gap=4, color=colour)
        else:
            c.text((b[0], m), f"${number}$", pos=side, gap=4, color=colour)
            c.text((a[0], m), STRUT + words, pos="right", gap=5)
    c.segment(at(0, 0), at(0, 3), color="ink", width=1.2)
    c.text(at(-790, 2.85), STRUT + "for the fold", pos="right", color="mutedtext", gap=0)
    c.text(at(790, 2.85), STRUT + "against it", pos="left", color="mutedtext", gap=0)
