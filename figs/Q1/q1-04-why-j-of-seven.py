"""Q1, Chapter 4, fig:vib-why-j-of-seven. CO at 25 degrees Celsius: the number of states, the chance of one state, and the share of each level."""

from _q1_04 import FULL, GREY, INK, KINETIC, PLUS, SQUARE, WARM, con, frame, math, page, shares, text

from chb.figlib import figure

H = 2.6
B = con("CO", "be") - con("CO", "alphae") / 2
SHARE = [100 * s for s in shares("CO", 298.15)]
ONE = [SHARE[0] * math.exp(-B * j * (j + 1) / WARM) for j in range(80)]
TOP = 24
assert max(range(80), key=SHARE.__getitem__) == 7 and round(SHARE[7], 1) == 8.3 and abs(SHARE[7] - 15 * ONE[7]) < 1e-9


@figure("q1-04-why-j-of-seven", size=(FULL, H), kind="graph",
        alt="Three bar graphs against J from 0 to 24. The number of states grows in a straight line, 1, 3, 5 and so on. The chance of one state falls from 0.9 percent to almost nothing. Their product climbs to 8.3 percent at J = 7 "
            "and falls again.")
def product(c):
    page(c, FULL, H)
    w = 3.05
    for i, (name, unit, vals, top, ticks, col) in enumerate(((r"\mathrm{states}", "", [2 * j + 1 for j in range(TOP + 1)], 52, (0, 25, 50), PLUS),
                                                             (r"\mathrm{one\ state}", r"\%", ONE, 1.04, (0, 0.5, 1), KINETIC), (r"\mathrm{level}", r"\%", SHARE, 10.4, (0, 5, 10), SQUARE))):
        x0 = 0.95 + 4.35 * i
        f = frame(c, (-0.8, TOP + 0.8), (0, top), (x0, 0.95, x0 + w, 5.7))
        f.axes("J", name, "", unit, xticks=(0, 10, 20), yticks=ticks, over=(0.05, 0.25))
        for j in range(TOP + 1):
            x = f(j, 0)[0]
            c.segment((x, f(0, 0)[1]), (x, f(0, vals[j])[1]), color=col if (i < 2 or j != 7) else INK, width=2.2)
        if i == 2:
            text(c, *f(7, SHARE[7]), "$J = 7$", INK, "above", gap=3)
        if i < 2:
            text(c, x0 + w + 0.62, 4.35, "×" if i == 0 else "=", GREY, size="Large")
