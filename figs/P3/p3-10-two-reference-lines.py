"""P3, Chapter 10, fig:mix-two-reference-lines. One curve, counted from Raoult's line and from Henry's line."""

from _p3 import page
from _p3_10 import FIRST, HENRY, K_HENRY, P_CHLOROFORM, chloroform, lines, pl, rows_39

from chb.figlib import FULL, figure

H = 3.3
X, P = 0.4934, 111.6


@figure("p3-10-two-reference-lines", size=(FULL, H), kind="graph",
        alt="Pressure of chloroform over mixtures with acetone against its mole fraction from 0 to 1. The measured curve touches "
            "Henry's line near zero and Raoult's line near one, and lies between them elsewhere. At a mole fraction of 0.4934 "
            "Henry's line has 73.0, the curve 111.6 and Raoult's line 144.6 millimetres of mercury.")
def two_reference_lines(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0, 300), box=(1.3, 0.9, 9.9, 7.4))
    f.axes(r"x_{\mathrm{B}}", r"p_{\mathrm{B}}", "", "mmHg", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 100, 200, 300))
    f.curve(lambda x: P_CHLOROFORM * x, color="muted", dash="dashed")
    f.curve(lambda x: K_HENRY * x, color=HENRY, dash="dash dot")
    f.curve(chloroform, color=FIRST)
    c.points(f.pts(*zip(*[r[:2] for r in rows_39()], strict=True)), r=1.9, color=FIRST)
    c.segment(f(X, 0), f(X, 144.6), color="ink", width=0.6, dash="dashed")
    c.points([f(X, P)], r=3.0, color=FIRST)
    for y, colour, words, pos, d in ((P_CHLOROFORM * X, "mutedtext", "144.6", "above left", (-0.05, 0.05)), (P, FIRST, "111.6", "right", (0.18, -0.08)),
                                     (K_HENRY * X, HENRY, "73.0", "below right", (0.08, 0.0))):
        if y != P:
            c.points([f(X, y)], r=2.2, color="muted" if colour == "mutedtext" else colour)
        c.text(f(X, y) + d, words, pos=pos, color=colour)
    lines(c, f(1, 293.1) + (0.15, 0), ("pure chloroform,", "$p^*$ = 293.1"), "right", "mutedtext")
    lines(c, f(1, K_HENRY) + (0.15, 0), ("among strangers", "only, $K$ = 148"), "right", HENRY)
    c.text(f(0.7, 205) + (-0.1, 0.15), "Raoult's line", pos="above left", color="mutedtext")
    c.text(f(0.74, 109) + (0.05, -0.1), "Henry's line", pos="below right", color=HENRY)
