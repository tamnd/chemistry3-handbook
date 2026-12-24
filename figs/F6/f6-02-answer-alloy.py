"""F6, Chapter 2, fig:alc-answer-bend. Left the density of gold with silver, right the volume of one gram."""

from _f6_02 import DENSITY, FULL, GREY, SLIP, SOURCE, alloy, curve, figure, page, plane, say

W50 = [k / 50 for k in range(51)]


@figure("f6-02-answer-alloy", size=(FULL * 0.9, 2.5), aspect="auto", kind="graph",
        alt="Two graphs against the share of gold in silver. Left the density: a curve from 10.5 to 19.3 that hangs below a dashed straight line, with the largest gap, 1.33, at 58 percent. "
            "Right the volume of one gram: a straight line that falls from 0.095 to 0.052 cubic centimetres.")
def bend(c):
    page(c, FULL * 0.9, 2.5)
    line = lambda w: w * 19.3 + (1 - w) * DENSITY["Ag"]
    top = max((k / 1000 for k in range(1001)), key=lambda w: line(w) - alloy(w, "Ag"))
    assert abs(top - 0.576) < 0.002 and abs(line(top) - alloy(top, "Ag") - 1.33) < 0.005
    at = plane(c, (0.9, 1.25, 5.6, 5.6), (0, 100), (10, 20), (0, 50, 100), (10, 12, 14, 16, 18, 20), "gold, percent", "density in g/cm³")
    c.segment(at(0, 10.5), at(100, 19.3), color=GREY, width=1.1, dash="dashed")
    curve(c, [at(100 * w, alloy(w, "Ag")) for w in W50], SOURCE, 2.0)
    c.segment(at(100 * top, alloy(top, "Ag")), at(100 * top, line(top)), color=SLIP, width=1.6)
    say(c, at(100 * top, 0)[0] + 0.15, at(0, 13.4)[1], "gap 1.33", pos="right", color=SLIP)
    at = plane(c, (7.25, 1.25, 11.8, 5.6), (0, 100), (0, 0.10), (0, 50, 100), (), "gold, percent", "volume of 1 g in cm³")
    for v, words in ((0, "0"), (0.05, "0.05"), (0.1, "0.10")):
        c.segment(at(0, v), at(100, v), color="#D8DDE3", width=0.5)
        say(c, 7.13, at(0, v)[1], words, pos="left")
    ends = 1 / DENSITY["Ag"], 1 / 19.3
    assert round(ends[0], 3) == 0.095 and round(ends[1], 3) == 0.052 and abs(1 / alloy(0.5, "Ag") - sum(ends) / 2) < 1e-12
    curve(c, [at(100 * w, 1 / alloy(w, "Ag")) for w in W50], SOURCE, 2.0)
    say(c, at(50, 0)[0], at(0, 0.03)[1], "a straight line", color=SOURCE)
