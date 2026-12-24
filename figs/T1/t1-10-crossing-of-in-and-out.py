"""T1, Chapter 10, Section 3. In and out against the level: the crossing, and the arrows that lead to it."""

from _t1_10 import FULL, GREY, IN, OUT, WATER, curve, dot, figure, math, page, plot, poly, words

H = 3.2
K = 2.5 / math.sqrt(5)
REST = (3.75 / K) ** 2
assert abs(REST - 11.25) < 1e-9


@figure("t1-10-crossing-of-in-and-out", size=(FULL, H), kind="graph",
        alt="Flow in millilitres a second against the level from 0 to 21 centimetres. The inflow is a flat line at 3.75. The outflow rises like a root: 1.25 at 1.25 centimetres, 2.5 at 5, 3.75 at 11.25 and 5 at 20. The two cross at 11.25 centimetres. On the axis of the level, an arrow on the left of this place points to the right and an arrow on the right points to the left.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.1, 10.6, 6.9), (0, 21), (0, 5.6), (0, 5, 11.25, 20), (0, 1.25, 2.5, 3.75, 5), "Level above the holes, cm", "Flow, mL/s")
    poly(c, at, [(0, 3.75), (21, 3.75)], IN)
    c.path([at(21 * (i / 80) ** 2, K * math.sqrt(21) * i / 80) for i in range(81)], color=OUT, width=1.6, dash="dashed")
    c.segment(at(REST, 0), at(REST, 3.75), color="muted", width=0.7, dash="dashed")
    for h in (1.25, 5, 20):
        dot(c, at(h, K * math.sqrt(h)), OUT, 0.08)
    dot(c, at(REST, 3.75), WATER, 0.14)
    words(c, 11.0, at(0, 3.75)[1], "in", pos="right", colour=IN)
    words(c, 11.0, at(0, 5.12)[1], "out", pos="right", colour=OUT)
    y = at(0, 0.6)[1]
    c.path([(at(3, 0)[0], y), (at(9.4, 0)[0], y)], color=WATER, width=2.2, arrow="->")
    c.path([(at(19.5, 0)[0], y), (at(13.1, 0)[0], y)], color=WATER, width=2.2, arrow="->")
    words(c, at(6.2, 0)[0], y + 0.4, "it rises", colour=WATER)
    words(c, at(16.3, 0)[0], y + 0.4, "it falls", colour=WATER)
    words(c, at(REST, 0)[0], at(0, 4.35)[1], "here it rests", pos="left", colour=GREY)
