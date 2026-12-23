"""S14, Chapter 11, fig:gia-check-explain. Three ideas of why graphite is soft."""

from _s14_11 import CARBON, LINE, LONE, STRUT, page, step

from chb.figlib import FULL, figure


def layer(c, x, y, n=6, a=0.6):
    p = [(x + a * k, y + (0.08 if k % 4 in (1, 2) else -0.08)) for k in range(n)]
    c.path(p, color=LINE, width=2.0)
    for q in p:
        c.circle(q, 0.14, n=36, fill=CARBON, color="white", width=0.5)


@figure("s14-11-check-explain-soft", size=(FULL, 1.8), kind="particles",
        alt="Three drawings. An: a ball that is pressed flat between two arrows. Binh: a ring of six balls in which two lines are torn. "
            "Chi: three layers seen from the edge, the upper one is pushed to the side, and all its lines are whole.")
def check_explain(c):
    page(c, FULL, 1.8)
    x, y = 2.0, 2.75
    import math
    c.polygon([(x + 0.95 * math.cos(t), y + 0.5 * math.sin(t)) for t in (2 * math.pi * k / 60 for k in range(60))], fill=CARBON, color="ink", width=0.8)
    c.arrow((x, y + 1.35), (x, y + 0.6), color=LONE, width=1.8)
    c.arrow((x, y - 1.35), (x, y - 0.6), color=LONE, width=1.8)
    q = (6.7, 2.75)
    p = [step(q, 30 + 60 * k, 1.0) for k in range(6)]
    for k in range(6):
        a, b = p[k], p[(k + 1) % 6]
        if k in (1, 4):
            for s, t in ((a, b), (b, a)):
                m = (s[0] + 0.36 * (t[0] - s[0]), s[1] + 0.36 * (t[1] - s[1]))
                c.segment(s, m, color=LONE, width=2.4)
                n = step(m, math.degrees(math.atan2(t[1] - s[1], t[0] - s[0])) + 90, 0.12)
                o = step(m, math.degrees(math.atan2(t[1] - s[1], t[0] - s[0])) - 90, 0.12)
                c.segment(n, o, color=LONE, width=1.6)
        else:
            c.segment(a, b, color=LINE, width=2.2)
    for a in p:
        c.circle(a, 0.18, n=36, fill=CARBON, color="white", width=0.5)
    for k, d in ((0, 0.0), (1, 0.0), (2, 0.75)):
        layer(c, 9.6 + d, 1.75 + 1.0 * k)
    c.arrow((10.7, 4.2), (12.2, 4.2), color=LONE, width=1.8)
    for x, words in ((2.0, "An"), (6.7, "Binh"), (11.35, "Chi")):
        c.text((x, 0.4), STRUT + words)
