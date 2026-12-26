"""P7, Chapter 12, fig:pou-other-amount-other-line. The same map for much more dissolved iron."""

from _p7 import page
from _p7_12 import IRON, STRUT, borders, draw, form, paper, say

from chb.figlib import figure

W = 5.03
MUCH = borders(-2)
assert round(MUCH["fe"] - IRON["fe"], 3) == 0.118 and round(IRON["p1"] - MUCH["p1"], 1) == 2.0 and round(IRON["p2"] - MUCH["p2"], 1) == 2.0


@figure("p7-12-other-amount-other-line", size=(W, 3.1), kind="graph",
        alt="The map of iron twice. Solid lines for a millionth of a mole in a litre, dashed lines for a hundredth. The field of dissolved iron with two charges shrinks: its floor rises by "
            "0.12 volts, and its right edge moves two units of pH to the left. The borders between two solids stay.")
def other(c):
    page(c, W, 3.1)
    f = paper(c, (1.5, 1.2, 12.1, 6.5))
    draw(c, f, width=1.5)
    draw(c, f, MUCH, names=("fe", "up", "hem2", "ion", "mag2", "magfe", "hemmag"), width=1.3, dash="dashed", color="accent")
    form(c, f(3.0, -0.1), r"$\mathbf{Fe^{2+}}$")
    form(c, f(10, 0.6), r"$\mathbf{Fe_2O_3}$")
    form(c, f(12.6, -0.68), r"$\mathbf{Fe_3O_4}$")
    form(c, f(3.5, -0.82), r"$\mathbf{Fe}$")
    for y, dash, ink, words in ((7.0, "solid", "ink", r"$10^{-6}$ mol/L"),):
        c.segment((6.2, y + 0.02), (7.0, y + 0.02), width=1.5, dash=dash, color=ink)
        c.text((7.1, y), STRUT + words, pos="right", gap=1)
    c.segment((9.2, 7.02), (10.0, 7.02), width=1.3, dash="dashed", color="accent")
    say(c, (10.1, 7.0), r"$10^{-2}$ mol/L", gap=1, color="accent")
