"""P4, Chapter 6, fig:nev-one-formula. The constant of the whole against the way back, with its two ends."""

from _p4_06 import BACK, FULL, GREY, HIDDEN, USED, frame, lg, page, steady

from chb.figlib import figure

assert steady(1, 10, 10) == 0.5 and steady(1, 1000, 10) < 0.01


@figure("p4-06-one-formula-two-ends", size=(FULL, 2.7), kind="graph",
        alt="The constant of the whole against the constant of the way back from 0.1 to 1000 per second, both axes logarithmic. On the left the curve is "
            "level at 1, which is k1. On the right it falls on the line K times k2. The two broken lines meet at a way back of 10, where the "
            "curve has 0.5.")
def ends(c):
    page(c, FULL, 2.7)
    f = frame(c, (-1, 3), (-2.3, 0.6), (1.35, 0.95, 12.3, 6.0))
    f.axes("k_{-1}", "k", "1/s", "1/s", xticks=range(-1, 4), xticklabels=["0.1", "1", "10", "100", "1000"], yticks=(-2, -1, 0),
           yticklabels=["0.01", "0.1", "1"], over=0.3)
    c.path([f(-1, 0), f(3, 0)], color=USED, width=0.9, dash="dashed")
    c.path([f(0.4, 0.6), f(3, -2)], color=BACK, width=0.9, dash="dashed")
    f.curve(lambda u: lg(steady(1, 10 ** u, 10)), -1, 3, color="ink", width=1.6)
    c.point(f(1, lg(0.5)), color=HIDDEN, r=2.8)
    c.label(f(1, lg(0.5)), "0.5", pos="below left", gap=4, color=HIDDEN, tick=True)
    c.label(f(2.4, 0), "k_1", pos="above", gap=3, color=USED)
    c.label(f(0.62, 0.38), "Kk_2", pos="right", gap=6, color=BACK)
    c.text(f(-0.4, -0.35), "nearly every B goes on", pos="below", gap=0, color=GREY)
    c.text(f(1.35, -1.6), "most B go back", pos="center", color=GREY)
