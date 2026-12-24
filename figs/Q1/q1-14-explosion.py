"""Q1, Chapter 14, fig:mis-explosion. The number of determinants for one to six water molecules in two sets, on a logarithmic scale."""

from _q1_14 import BETTER, FULL, INK, KINETIC, ONE, frame, math, page, text, ways

from chb.figlib import figure

H = 3.3
LARGEST = 1e15                                                   # more than this many, Shayit and others 2025
SETS = ((24, "o", BETTER, "cc-pVDZ, 24 functions each"), (13, "s", ONE, "6-31G, 13 functions each"))
assert ways(13, 10) == 1656369


@figure("q1-14-explosion", size=(FULL, H), kind="graph",
        alt="A graph with a logarithmic scale from 1 to ten to the 70. For one to six water molecules the dots of the larger set climb from ten to the 9 to ten to the 62, those of the smaller set from ten to the 6 to ten to the 43. A broken line at ten to the 15 lies below nearly all of them.")
def explosion(c):
    page(c, FULL, H)
    f = frame(c, (0.5, 6.5), (0, 70), (1.7, 1.35, 9.2, 7.3))
    f.axes("", "", xticks=range(1, 7), yticks=range(0, 71, 10), yticklabels=["1"] + [rf"$10^{{{k}}}$" for k in range(10, 71, 10)], grid=False)
    for m, shape, col, words in SETS:
        p = [f(k, math.log10(ways(m * k, 10 * k))) for k in range(1, 7)]
        c.path(p, color=col, width=1.0, dash="solid" if m == 24 else "dashed")
        for q in p:
            if shape == "o":
                c.circle(q, 0.11, n=40, color=col, fill=col)
            else:
                c.path([(q[0] - 0.11, q[1] - 0.11), (q[0] + 0.11, q[1] - 0.11), (q[0] + 0.11, q[1] + 0.11), (q[0] - 0.11, q[1] + 0.11)], closed=True, color=col, fill="white", width=1.2)
        text(c, *p[-1], words, INK, "right", gap=8)
    c.segment(f(0.5, math.log10(LARGEST)), f(6.5, math.log10(LARGEST)), color=KINETIC, width=1.2, dash="dashed")
    text(c, *f(6.5, math.log10(LARGEST)), "the largest that we found", KINETIC, "right", gap=4)
    text(c, *f(3.5, 0), "water molecules", INK, "below", gap=20)
    text(c, 1.7, 7.5, "determinants", INK, "right", gap=6)
