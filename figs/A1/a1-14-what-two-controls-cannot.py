"""A1, Chapter 14, fig:qua-cannot. A sample far outside the two controls, and a laboratory whose results are a cloud. The numbers are invented."""

from _a1_14 import ANALYTE, GREY, TITRANT, WRONG, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CLOUD = ((12, 25), (20, 12), (27, 40), (35, 22), (43, 58), (52, 40), (60, 76), (68, 55), (76, 88), (84, 72))


def square(c, p, r=0.12):
    c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], fill=TITRANT, color="white", width=0.7)


@figure("a1-14-what-two-controls-cannot", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two charts with a diagonal. Left two controls at small contents, each with a bar. All lines through the bars form a fan that is narrow between the controls and very wide at the sample far to the right. Right a "
            "cloud of points around the diagonal, and a line through two of them that misses most of the others.")
def cannot(c):
    page(c, FULL, 2.6)
    for k in (0, 1):
        x = 0.75 + 6.8 * k
        f = ph.Frame(c, (0, 105), (0, 105), box=(x, 0.95, x + 5.7, 5.65))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.05)
        c.segment(f(0, 0), f(103, 103), color="muted", width=1.0, dash="dashed")
        words(c, (x + 2.85, 6.15), (r"\textbf{the sample lies far outside}", r"\textbf{the results are a cloud}")[k])
        words(c, (x + 5.7, 0.5), "what is there", pos="left", colour="mutedtext")
        words(c, (x + 0.12, 5.35), "what is found", pos="right", colour="mutedtext")
        if k == 0:
            lo = lambda t: 15 - 4 + (20 + 8) / 20 * (t - 15)
            hi = lambda t: 15 + 4 + (20 - 8) / 20 * (t - 15)
            mid = 25
            top, low = lo, hi
            left = [tuple(f(t, max(0, min(top(t), low(t))))) for t in (2, mid, 77)]
            right = [tuple(f(t, max(top(t), low(t)))) for t in (77, mid, 2)]
            c.polygon(left + right, fill=tint(WRONG, 0.86), color=None)
            for t in (15, 35):
                c.segment(f(t, t - 4), f(t, t + 4), color=TITRANT, width=1.6)
                square(c, f(t, t))
            c.arrow(f(77, low(77)), f(77, top(77)), color=WRONG, width=1.4, both=True)
            words(c, tuple(f(79, 60)), "the sample", pos="right", colour=WRONG)
            words(c, tuple(f(79, 52)), "is somewhere", pos="right", colour=WRONG)
            words(c, tuple(f(79, 44)), "here", pos="right", colour=WRONG)
            words(c, tuple(f(28, 14)), "two controls", pos="right", colour=TITRANT)
        else:
            a, b = CLOUD[1], CLOUD[4]
            m = (b[1] - a[1]) / (b[0] - a[0])
            c.segment(f(a[0] - 5, a[1] - 5 * m), f(65, a[1] + m * (65 - a[0])), color=TITRANT, width=1.4)
            for p in CLOUD:
                if p in (a, b):
                    square(c, f(*p))
                else:
                    c.circle(f(*p), 0.1, n=20, fill=ANALYTE, color=None)
            words(c, tuple(f(50, 16)), "a line through two", pos="right", colour=TITRANT)
            words(c, tuple(f(50, 8)), "misses the others", pos="right", colour=TITRANT)
