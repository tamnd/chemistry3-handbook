"""P3, Chapter 12, fig:ext-steep-ends. The first molecules of B, for four values of the standard Gibbs energy."""

import math

from _p3_12 import GIBBS, RT, bottom, dot, page, ph, tint, valley

from chb.figlib import FULL, figure

COLOURS = "real"
CASES = ((100, "+100 kJ/mol"), (50, "+50"), (20, "+20"), (5, "+5"))


def small(x, gibbs):
    """G for a small share x, without the loss of digits; and the exact value for a large one."""
    if x > 1e-4:
        return valley(x, gibbs)
    return x * gibbs + RT * (x * math.log(x) - x + x * x / 2)


assert round(bottom(100) * 1e18) == 3 and abs(small(1e-5, 5) - valley(1e-5, 5)) < 1e-9


@figure("p3-12-steep-ends", size=(FULL, 2.9), kind="graph",
        alt="Four curves over the share of B, from 10 to the minus 20 up to 1 in factors of ten. Each one starts at zero, falls into a dip, and then "
            "climbs steeply. For plus 100 kJ/mol the dip lies at 3 times 10 to the minus 18, for plus 50 at 2 times 10 to the minus 9, for "
            "plus 20 at 3 in ten thousand, and for plus 5 at 12 percent. The depth of each dip is drawn equal.")
def steep(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (-20, 0.3), (-1.25, 0.9), box=(0.9, 1.05, 12.0, 6.2))
    f.axes("x", "", "", "", xticks=(-20, -15, -10, -5, 0), xticklabels=("10⁻²⁰", "10⁻¹⁵", "10⁻¹⁰", "10⁻⁵", "1"), yticks=(), grid=False)
    c.segment(f(-20, 0), f(0.3, 0), color="muted", width=0.7)
    c.text(f(-20, 0.9), "$G_\\mathrm{sys}$, each curve on its own scale", pos="right", color=GIBBS, gap=4)
    for k, (gibbs, name) in enumerate(CASES):
        x = bottom(gibbs)
        deep = -small(x, gibbs)
        colour = tint(GIBBS, 0.0 if k % 2 == 0 else 0.25)
        top = min(-1e-9, math.log10(x) + 0.75)
        while small(10**top, gibbs) / deep > 0.62:
            top -= 0.005
        f.curve(lambda u, g=gibbs, d=deep: small(10**u, g) / d, -20, top, color=colour, width=1.7, n=800)
        dot(c, f(math.log10(x), -1))
        c.segment(f(math.log10(x), -1), f(math.log10(x), -1.25), color="muted", width=0.7, dash="dashed")
        c.text(f(top, 0.62), name, pos="above", color=GIBBS, gap=2)
