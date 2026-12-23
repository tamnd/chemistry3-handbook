"""P3, Chapter 10, fig:mix-excess-of-g. The excess Gibbs energy of three mixtures of 1900."""

from _p3 import page
from _p3_10 import BROMIDES, CS2_ACETONE, FIRST, SECOND, excess, lines, pl, rows_39

from chb.figlib import FULL, figure

H = 3.0


def dots(t, first, second, kelvin):
    return [(float(x) / 100, excess(float(x) / 100, a, b, first, second, kelvin))
            for x, a, b in zip(t["x_percent"], t["p1_mmHg"], t["p2_mmHg"], strict=True) if 2.5 < x < 97.5]


ONE = [(x, excess(x, a, b, 293.1, 344.5)) for x, a, b, _ in rows_39()]
TWO = dots(BROMIDES, 127.2, 172.6, 358.2)
THREE = dots(CS2_ACETONE, 512.3, 343.8, 308.32)
assert max(abs(g) for _, g in TWO) < 0.06


@figure("p3-10-excess-of-g", size=(FULL, H), kind="graph",
        alt="Excess Gibbs energy in kilojoules per mole against the mole fraction for three mixtures. Carbon disulfide and acetone make "
            "an arch above zero with its top near 1.05. The two bromides lie on zero. Chloroform and acetone make an arch below zero with "
            "its lowest point near minus 0.60.")
def excess_of_g(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (-0.8, 1.2), box=(1.2, 0.8, 9.0, 6.7))
    f.axes(r"x_{\mathrm{A}}", r"G^{\mathrm{E}}_{\mathrm{m}}", "", "kJ/mol", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(-0.8, -0.4, 0, 0.4, 0.8, 1.2))
    c.segment(f(0, 0), f(1, 0), color="muted", width=0.9)
    f.curve(lambda x: 4.09 * x * (1 - x), color=FIRST, width=0.7, dash="dashed")
    for d, colour in ((THREE, FIRST), (TWO, "ink"), (ONE, SECOND)):
        c.points([f(*p) for p in d], r=2.2, color=colour)
    lines(c, f(1, 0.85) + (0.1, 0), ("carbon disulfide", "and acetone"), "right", FIRST)
    lines(c, f(1, 0.02) + (0.1, 0), ("two bromides",), "right")
    lines(c, f(1, -0.5) + (0.1, 0), ("chloroform", "and acetone"), "right", SECOND)
    c.text(f(0.5, 0.86), r"$4.09\,x_{\mathrm{A}}x_{\mathrm{B}}$", color=FIRST)
