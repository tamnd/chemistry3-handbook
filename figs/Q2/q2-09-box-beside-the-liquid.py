"""Q2, Chapter 9, fig:spr-beside. The neighbours in the box of 108 balls beside those that were measured in liquid argon."""

from _q2_09 import FIELD, FULL, GREY, MEASURED, SIDE, argon, computed, graph, page, pi, rows, through, words

from chb.figlib import figure


@figure("q2-09-box-beside-the-liquid", size=(FULL, 2.9), kind="graph",
        alt="The function g of r from 0.3 to 0.85 nanometre. The measured curve is near zero at 0.3, has a peak of 3.1 at 0.36, a valley of 0.6 at 0.52 and a "
            "second hill of 1.3 at 0.70. The rings of the run lie near it. Their peak is 3.2 at 0.375, a little farther out, and the end "
            "of the curve at 0.86 nanometre is half the side of the box.")
def fig(c):
    page(c, FULL, 2.9)
    f = graph(c, (1.3, 1.5, 10.2, 6.1), (0.3, 0.9), (0, 3.5), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), (0, 1, 2, 3), "distance r / nm", "g")
    c.path([f(0.3, 1), f(0.9, 1)], color=GREY, width=0.8, dash="dashed")
    real = [(float(r["r_nm"]), float(r["g"])) for r in rows("P6/liquid-argon-85k/extract/g.csv")]
    top = max(real, key=lambda p: p[1])
    assert (round(top[1], 2), round(top[0], 3)) == (3.13, 0.364), top
    through(c, f, [p for p in real if p[0] < 0.901], color=MEASURED, width=1.8)
    run = []
    for r in argon("shells"):
        a, b = r["from_nm"], r["to_nm"]
        chance = 108 * 107 / 2 * 4 * pi * (b ** 3 - a ** 3) / 3 / SIDE ** 3 * r["frames"]
        run.append(((a + b) / 2, r["pairs_seed_1"] / chance if chance else 0))
    peak = max(run, key=lambda p: p[1])
    assert round(peak[0], 3) == 0.375 and 3.1 < peak[1] < 3.3, peak
    computed(c, [f(*p) for p in run if 0.3 < p[0] < 0.86 and p[1] <= 3.5])
    c.path([f(SIDE / 2, 0), f(SIDE / 2, 3.2)], color=FIELD, width=0.9, dash="dashed")
    words(c, 10.4, 5.6, "half of the side", pos="right", color=FIELD)
    c.segment((10.5, 4.6), (11.0, 4.6), color=MEASURED, width=1.8)
    words(c, 11.2, 4.6, "measured,", pos="right")
    words(c, 11.2, 4.15, "85 K", pos="right")
    computed(c, [(10.75, 3.3)])
    words(c, 11.2, 3.3, "108 balls,", pos="right")
    words(c, 11.2, 2.85, "86 K", pos="right")
