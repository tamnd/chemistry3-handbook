"""P4, Chapter 1, fig:rat-two-equations-one-flask. One bulb, and two people who write about it."""

import random

from _p4_01 import FORMED, FULL, USED, card, page, tint

from chb.figlib import figure

LEFT, GONE = 8, 4                                      # molecules of N2O5 that are left, and that fell apart


@figure("p4-01-two-equations-one-flask", size=(FULL, 1.75), kind="drawing",
        alt="In the middle a round glass bulb with 8 blue discs for N2O5, 8 brown discs for NO2 and 2 rings for O2. On the left a "
            "card: with one N2O5 in the equation the rate is 3.98 kilopascals per minute and k is 0.0900 per minute. On the "
            "right a card: with two N2O5 in the equation the rate is 1.99 and k is 0.0450.")
def two_writers(c):
    page(c, FULL, 1.75)
    c.circle((6.73, 2.55), 1.72, width=1.1, fill=tint(FORMED, 0.93))
    c.path([(6.45, 4.24), (6.45, 4.42), (7.01, 4.42), (7.01, 4.24)], width=1.1)
    rnd, at = random.Random(3), []
    while len(at) < LEFT + 2 * GONE + GONE // 2:
        p = (6.73 + rnd.uniform(-1.5, 1.5), 2.55 + rnd.uniform(-1.5, 1.5))
        if (p[0] - 6.73) ** 2 + (p[1] - 2.55) ** 2 < 1.4 ** 2 and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.45 ** 2 for q in at):
            at.append(p)
    for i, p in enumerate(at):
        if i < LEFT:
            c.circle(p, 0.19, n=36, color=USED, fill=USED, width=0.8)
        elif i < LEFT + 2 * GONE:
            c.circle(p, 0.15, n=36, color=FORMED, fill=FORMED, width=0.8)
        else:
            c.circle(p, 0.13, n=36, color=FORMED, fill="white", width=1.0)
    for x, name, colour, fill in ((5.25, "N_2O_5", USED, USED), (6.75, "NO_2", FORMED, FORMED), (7.95, "O_2", FORMED, "white")):
        c.circle((x, 0.32), 0.13, n=36, color=colour, fill=fill, width=0.9)
        c.label((x + 0.15, 0.32), rf"\mathrm{{{name}}}", pos="right", color=colour)
    for x0, eq, rate, k in ((0.03, r"\mathrm{N_2O_5 \longrightarrow 2\,NO_2 + \frac{1}{2}\,O_2}", "3.98", "0.0900"),
                            (8.93, r"\mathrm{2\,N_2O_5 \longrightarrow 4\,NO_2 + O_2}", "1.99", "0.0450")):
        card(c, x0, 0.95, x0 + 4.5, 4.05, "muted")
        c.label((x0 + 2.25, 3.45), eq, pos="center")
        c.label((x0 + 2.25, 2.45), rf"r = {rate}\ \mathrm{{kPa/min}}", pos="center")
        c.label((x0 + 2.25, 1.55), rf"k = {k}\ \mathrm{{min^{{-1}}}}", pos="center")
    c.segment((4.56, 2.5), (4.98, 2.5), color="muted", width=0.6)
    c.segment((8.48, 2.5), (8.9, 2.5), color="muted", width=0.6)
