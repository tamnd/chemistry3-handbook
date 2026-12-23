"""P3, Chapter 10, fig:mix-activity-from-vapour. One row of the table gives an activity and a coefficient: two ratios of heights."""

from _p3 import page
from _p3_10 import FIRST, P_CHLOROFORM, chloroform, pl, rows_39

from chb.figlib import FULL, figure

H = 3.2
X, P = 0.4934, 111.6
A, G = P / P_CHLOROFORM, P / (P_CHLOROFORM * X)
assert (round(A, 3), round(G, 2)) == (0.381, 0.77)


@figure("p3-10-activity-from-vapour", size=(FULL, H), kind="graph",
        alt="Pressure of chloroform against its mole fraction, with Raoult's line and the measured curve. At 0.4934 an arrow shows "
            "the height of the dot, 111.6. A second arrow beside it goes up to Raoult's line, 144.6. A third at the right edge goes "
            "up to pure chloroform, 293.1. The first over the third is the activity, 0.381. The first over the second is the "
            "coefficient, 0.77.")
def activity_from_vapour(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0, 300), box=(1.2, 0.9, 7.6, 7.1))
    f.axes(r"x_{\mathrm{A}}", r"p_{\mathrm{A}}", "", "mmHg", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 100, 200, 300))
    f.curve(lambda x: P_CHLOROFORM * x, color="muted", dash="dashed")
    f.curve(chloroform, color=FIRST, width=0.9)
    c.points(f.pts(*zip(*[r[:2] for r in rows_39()], strict=True)), r=1.7, color=FIRST)
    c.points([f(X, P)], r=3.0, color=FIRST)
    c.segment(f(X, P) + (-0.4, 0), f(X, P), color=FIRST, width=0.7, dash="dashed")
    c.arrow(f(X, 0) + (-0.32, 0), f(X, P) + (-0.32, 0), color=FIRST, width=1.4)
    c.arrow(f(X, 0), f(X, P_CHLOROFORM * X), color="ink", width=1.0)
    c.arrow(f(1, 0), f(1, 290), color="ink", width=1.0)
    c.text(f(X, 50) + (-0.4, 0), "1", pos="left", color=FIRST)
    c.text(f(X, 50) + (0.08, 0), "2", pos="right")
    c.text(f(1, 150) + (-0.08, 0), "3", pos="left")
    x = 9.1
    for y, name, over, value, words in ((5.6, r"a_{\mathrm{A}}", "3", f"\\frac{{111.6}}{{293.1}} = {A:.3f}", "the activity, 1 over 3"),
                                        (3.1, r"\gamma_{\mathrm{A}}", "2", f"\\frac{{111.6}}{{144.6}} = {G:.2f}", "the coefficient, 1 over 2")):
        c.text((x, y), words, pos="right")
        c.label((x, y - 0.85), f"{name} = {value}", pos="right")
