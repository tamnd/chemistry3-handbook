"""Q2, Chapter 6, fig:ens-two-staircases. The steps for the shift, where the number of molecules stays, and for the pair of water molecules."""

from _q2_06 import FLY, FULL, GREY, HYBRID, SHAKE, SMALL, TURN, figure, graph, page, rect, words
from _q2_06_runs import change, pair, shift

H = 3.1
TWO = ((change(shift()), r"CO + H$_2$O $\to$ CO$_2$ + H$_2$", "two molecules on both sides"), (change(pair()), r"2 H$_2$O $\to$ (H$_2$O)$_2$", "two molecules become one"))


@figure("q2-06-same-staircase-two-reactions", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    for i, (s, name, note) in enumerate(TWO):
        x0 = 1.3 + 6.4 * i
        g = graph(c, (x0, 1.5, x0 + 5.4, 6.2), (0, 6), (-40, 40), [], [-40, -20, 0, 20, 40], "", "")
        c.segment(g(0, 0), g(6, 0), width=0.9)
        bars = ((r"$\Delta E$", s["E"], GREY), ("zero", s["zero"], SHAKE), ("heat", s["heat"] + s["push"], TURN), (r"$-T\Delta S$", -298.15 * s["S"] / 1000, HYBRID), (r"$\Delta G$", s["G"], FLY))
        for j, (label, v, color) in enumerate(bars):
            a, b = g(0.35 + 1.1 * j, 0), g(0.35 + 1.1 * j + 0.85, v)
            rect(c, a[0], min(a[1], b[1]), b[0], max(a[1], b[1]), color=color, fill=color, k=0.65, width=0.7)
            words(c, (a[0] + b[0]) / 2, b[1] + (0.22 if v >= 0 else -0.24), f"{v:.1f}".replace("-", "$-$"), size=SMALL, color=color)
            words(c, (a[0] + b[0]) / 2, 1.1, label, size=SMALL, color=color)
        words(c, x0 + 2.7, 6.9, name)
        words(c, x0 + 2.7, 6.48, note, size=SMALL, color=GREY)
    words(c, 0.2, 7.3, "kJ/mol", pos="right", size=SMALL)
    words(c, 6.73, 0.4, r"298.15 K and 1 bar; left B3LYP, right B3LYP-D4, both with def2-TZVP; heat with $pV$", size=SMALL, color=GREY)
