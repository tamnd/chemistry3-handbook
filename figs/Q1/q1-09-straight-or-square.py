"""Q1, Chapter 9, fig:nud-straight-or-square. The levels 1 and 2 of hydrogen against the field, in one scale of energy."""

from _q1_09 import EH, FULL, INK, KINETIC, PLUS, TOTAL, W, frame, line, page, text

from chb.figlib import figure

H = 2.7
UNIT = 1e7 / 5.142206e11                                           # 10^7 V/m in the unit of the atom
first = lambda f: -2.25 * (f * UNIT) ** 2 * EH * 1000              # meV
half = lambda f: 3 * f * UNIT * EH * 1000
assert round(half(1), 1) == 1.6 and -1e-4 < first(2) < 0


@figure("q1-09-straight-or-square", size=(FULL, H), kind="graph",
        alt="Two graphs of the shift in meV against the field from 0 to 20 million volts per metre. Left, level 1: a flat line at zero. Right, level 2: from one point a straight line goes up, one goes down and one stays at zero. At 20 million volts per metre they are at 3.2, 0 and -3.2 meV.")
def straight(c):
    page(c, FULL, H)
    for x0, x1, words, curves in ((1.2, 5.9, "level 1", ((first, TOTAL),)), (8.0, W - 0.75, "level 2", ((half, KINETIC), (lambda f: 0, TOTAL), (lambda f: -half(f), PLUS)))):
        f = frame(c, (0, 2), (-4, 4), (x0, 1.65, x1, 5.6))
        f.axes(r"\mathcal{E}", r"\Delta E", "", "meV", xticks=[0, 1, 2], yticks=[-4, -2, 0, 2, 4], over=0.2)
        for g, col in curves:
            line(c, f, g, 0, 2, col, 2.2)
        text(c, (x0 + x1) / 2, 0.45, r"field in $10^7$ V/m")
        text(c, *f(0.35, 3.2), words, INK, "right", gap=0)
        if len(curves) > 1:
            text(c, *f(2, 0), "two states", INK, "above left", gap=3)
