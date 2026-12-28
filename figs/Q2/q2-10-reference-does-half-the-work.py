"""Q2, Chapter 10, fig:irn-reference-work. The CH3 atom of acetone by four ways: its shielding and its shift."""

from _q2_10 import FULL, GREY, HF, HYBRID, SMALL, carbon, computed, measured, page, pl, tms, words

from chb.figlib import figure


WAYS = (("HF", "6-31g*"), ("B3LYP", "3-21g"), ("B3LYP", "6-31g*"), ("B3LYP", "6-311g**"))
NAMES = ("HF/6-31G*", "B3LYP/3-21G", "B3LYP/6-31G*", "B3LYP/6-311G**")


@figure("q2-10-reference-does-half-the-work", size=(FULL, 2.3), kind="graph",
        alt="Four rows, one for each way to compute. Left, the shielding of the CH3 carbon atom of acetone: the four rings are spread over many ppm. Right, the "
            "shift with the reference of the same way, on a scale with the same step: the rings stand much closer together, near the measured mark at 30.9.")
def fig(c):
    page(c, FULL, 2.3)
    s = [carbon("acetone", w)["CH3"] for w in WAYS]
    d = [tms(w) - v for w, v in zip(WAYS, s)]
    wide = 10 * (int((max(s) - min(s)) / 10) + 2)
    for x0, values, name, mark in ((3.6, s, "shielding / ppm", None), (8.9, d, "shift / ppm", 30.92)):
        start = 5 * int((min(values) + max(values) - wide) / 10)
        f = pl.Frame(c, (start, start + wide), (0, 4), box=(x0, 1.3, x0 + 4.3, 5.2))
        c.segment((x0, 1.3), (x0 + 4.3, 1.3), width=0.9)
        for t in range(start, start + wide + 1, 10):
            c.segment((f(t, 0)[0], 1.3), (f(t, 0)[0], 1.2), width=0.8)
            words(c, f(t, 0)[0], 0.95, str(t), size=SMALL)
        words(c, x0 + 2.15, 0.4, name)
        if mark:
            c.segment(f(mark, 0), f(mark, 4), color=GREY, width=0.8, dash="dashed")
            measured(c, [f(mark, 4)])
        for i, v in enumerate(values):
            c.segment(f(start, 3.5 - i), f(start + wide, 3.5 - i), color=GREY, width=0.3)
            computed(c, [f(v, 3.5 - i)], color=HF if i == 0 else HYBRID)
        if mark is None:
            for i, n in enumerate(NAMES):
                words(c, 3.4, f(start, 3.5 - i)[1], n, pos="left", color=HF if i == 0 else HYBRID)
