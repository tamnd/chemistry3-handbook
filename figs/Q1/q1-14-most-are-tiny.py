"""Q1, Chapter 14, fig:mis-most-are-tiny. The weights of all 1,656,369 determinants of water in the set 6-31G, in falling order."""

from _q1_14 import BETTER, FULL, INK, KINETIC, WALL, frame, math, page, read, text, ways

from chb.figlib import figure

H = 3.2


@figure("q1-14-most-are-tiny", size=(FULL, H), kind="graph",
        alt="Both scales are logarithmic. The first weight is near 1. The next eight lie between three thousandths and seven ten-thousandths, the thousandth is near one half of a millionth, and after a hundred thousand the line falls to nothing. Two dashed lines mark 99 percent at place 106 and 99.9 percent at place 463.")
def tiny(c):
    page(c, FULL, H)
    r, e = read("water-weights"), read("water-energy")[0]
    assert e["determinants"] == ways(13, 10) == 1656369
    low = -16
    f = frame(c, (0, 6.4), (low, 0.6), (1.6, 1.15, 12.6, 7.0))
    f.axes("", "", xticks=range(7), xticklabels=["1", "10", "100"] + [rf"$10^{k}$" for k in (3, 4, 5, 6)], yticks=range(-16, 1, 4), yticklabels=[rf"$10^{{{k}}}$" for k in (-16, -12, -8, -4)] + ["1"], over=(0.1, 0.15))
    p = [f(math.log10(q["rank"]), math.log10(q["weight"])) for q in r if q["weight"] > 10.0**low]
    c.path(p, color=BETTER, width=1.9)
    for q in p[:9]:
        c.circle(q, 0.09, n=30, color=BETTER, fill=BETTER)
    for n, words, y in ((e["n_for_99"], r"99\,\%", -0.2), (e["n_for_999"], r"99.9\,\%", -0.2)):
        x = math.log10(n)
        c.segment(f(x, low), f(x, -0.9), color=KINETIC, width=0.9, dash="dashed")
        text(c, *f(x, -0.9), words, KINETIC, "above", gap=3)
    text(c, 0.2, 7.5, "weight", INK, "right", gap=0)
    text(c, *f(3.2, low), "place in the row", INK, "below", gap=20)
