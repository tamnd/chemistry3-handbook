"""O3, Chapter 2: each ch2 the same step."""

from _o3_02 import CHAINS, fit
from _o3_02_draw import FULL, page, axes, IN, POINT, words, figure


@figure("o3-02-each-ch2-the-same-step", size=(FULL, 3.45), aspect="auto", kind="graph",
        alt="Above, the heats of formation of eight chains from ethane, minus 84.0, to decane, minus 249.7 kilojoules per "
            "mole, against the number of CH2 groups. They lie on a straight line that falls by 20.7 for each group. Below, "
            "the distances from the line, forty times larger: none is larger than 0.5, and they go up and down without order.")
def each_ch2_the_same_step(c):
    page(c, FULL, 3.45)
    slope, _, start, _ = fit([(n, e) for n, e, _ in CHAINS.values()])
    at = axes(c, (1.7, 10.4, 3.75, 7.95), (0, 8.6), (-260, -50), [], [-250, -200, -150, -100], "", "heat of formation, kJ/mol")
    c.segment(at(0, start), at(8.6, start + 8.6 * slope), color=IN, width=1.2)
    k40 = 40 * 4.2 / 210
    low = axes(c, (1.7, 10.4, 1.05, 1.05 + 1.5 * k40), (0, 8.6), (-0.75, 0.75), list(range(9)), [-0.5, 0, 0.5], "number of $\\mathrm{CH_2}$ groups", "distance from the line, 40 times larger")
    c.segment(low(0, 0), low(8.6, 0), color=IN, width=1.0)
    for name, (n, e, _) in CHAINS.items():
        c.circle(at(n, e), 0.09, fill=POINT, color=POINT, width=0.6)
        c.segment(low(n, 0), low(n, e - start - slope * n), color=POINT, width=0.8)
        c.circle(low(n, e - start - slope * n), 0.08, fill=POINT, color=POINT, width=0.6)
        if name in ("ethane", "butane", "decane"):
            x, y = at(n, e)
            words(c, x + 0.18, y + 0.22, name, pos="right")
    x, y = at(5, start + 5 * slope)
    x2, y2 = at(6, start + 6 * slope)
    c.path([(x, y), (x2, y), (x2, y2)], color="mutedtext", width=0.7, dash="dashed")
    words(c, x2 + 0.15, (y + y2) / 2 + 0.12, "$-$20.7 for one more $\\mathrm{CH_2}$", IN, pos="right")
