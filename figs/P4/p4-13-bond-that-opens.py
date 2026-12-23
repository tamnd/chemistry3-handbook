"""P4, Chapter 13, fig:jum-bond-that-opens. A model: two parts pushed apart, with the last speed 1 km/s."""

from _p4_13 import FULL, HIDDEN, USED, UNDER, ball, frame, math, page, tint

from chb.figlib import figure

R0, SOFT, V = 1.7, 0.2, 0.01                           # Å, Å, Å/fs (1 km/s)
r = lambda t: R0 + 2 * SOFT * math.log(math.cosh(V * t / (2 * SOFT)))
WINDOW = (2.1, 2.5)
_t = [t / 10 for t in range(3000) if WINDOW[0] <= r(t / 10) <= WINDOW[1]]
SEEN = (_t[0], _t[-1])
assert 0.0095 < (r(250) - r(200)) / 50 < 0.0101 and 60 < SEEN[0] < 80 and 100 < SEEN[1] < 125


@figure("p4-13-bond-that-opens", size=(FULL, 3.2), kind="graph",
        alt="Upper graph: the distance between two parts over 250 femtoseconds. It is 1.7 angstrom, grows slowly at first and then as a straight line. A purple stripe marks the lengths from 2.1 to 2.5 angstrom. Lower graph: a band for this "
            "length is there only from about 70 to 110 femtoseconds.")
def bond(c):
    page(c, FULL, 3.2)
    f = frame(c, (0, 250), (1, 4), (1.2, 3.2, 9.6, 7.0))
    c.polygon([f(0, WINDOW[0]), f(250, WINDOW[0]), f(250, WINDOW[1]), f(0, WINDOW[1])], fill=tint(HIDDEN, 0.8), color=None, layer=UNDER)
    f.axes("", "\\mathrm{distance}", "", "Å", xticks=(0, 50, 100, 150, 200, 250), xticklabels=[""] * 6, yticks=(1, 2, 3, 4), over=0.3)
    f.curve(r, 0, 250, color=USED, width=2.2)
    g = frame(c, (0, 250), (0, 1), (1.2, 1.05, 9.6, 2.3))
    g.axes("t", "\\mathrm{band}", "fs", "", xticks=(0, 50, 100, 150, 200, 250), yticks=(), over=0.3)
    mid, half = sum(SEEN) / 2, (SEEN[1] - SEEN[0]) / 2
    g.curve(lambda t: 0.9 * math.exp(-0.5 * ((t - mid) / (0.8 * half)) ** 2), 0, 250, color=HIDDEN, width=2.0, n=300)
    for t in SEEN:
        c.path([tuple(f(t, r(t))), tuple(g(t, 0))], color=HIDDEN, width=0.8, dash="dashed")
    c.text(f(245, 2.3), "the length that the probe sees", pos="left", gap=0, color=HIDDEN)
    for y, d in ((3.55, 1.7), (5.05, 2.3), (6.55, 3.4)):
        ball(c, 10.7, y, "A", USED, 0.27)
        ball(c, 10.7 + 0.45 * d * 0.9, y, "B", USED, 0.27)
    c.text((11.4, 7.3), "the two parts", pos="center", color=USED)
