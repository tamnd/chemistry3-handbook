"""P7, Chapter 12, fig:pou-leaning-line. A border with electrons and hydrogen ions."""

from _p7 import page
from _p7_12 import HEM_FILL, IRON, S, field, form, paper, say

from chb.figlib import figure

W = 4.5
LOW, HIGH = 1.37, 6.75


def border(x):
    return IRON["hem2"] - 3 * S * x


assert round(border(4), 3) == 0.303 and round(border(4) - border(5), 4) == 0.1775


@figure("p7-12-leaning-line", size=(W, 2.75), kind="graph",
        alt="A line that falls from 0.77 volts at pH 1.37 to -0.18 volts at pH 6.75 parts dissolved iron with two charges, below, from solid Fe2O3, above. A small step shows one unit of pH to "
            "the right and 0.1775 volts down.")
def leaning(c):
    page(c, W, 2.75)
    f = paper(c, (1.5, 1.2, 10.9, 6.2), y=(-0.4, 1.0), yt=(-0.4, 0, 0.4, 0.8), x=(0, 8), xt=range(9))
    field(c, f, [(LOW, border(LOW)), (HIGH, border(HIGH)), (8, border(HIGH)), (8, 1), (LOW, 1)], HEM_FILL)
    c.segment(f(LOW, border(LOW)), f(HIGH, border(HIGH)), width=1.8, color="accent")
    c.path([f(4, border(4)), f(5, border(4)), f(5, border(5))], width=0.9)
    say(c, f(4.5, border(4) + 0.01), "1 unit of pH", pos="above", gap=1)
    say(c, f(5.05, border(4.4)), "0.1775 V", pos="right", gap=2)
    form(c, f(2.0, -0.1), r"$\mathbf{Fe^{2+}}$, dissolved")
    form(c, f(5.4, 0.72), r"$\mathbf{Fe_2O_3}$, a solid")
