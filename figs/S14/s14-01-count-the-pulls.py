"""S14, Chapter 1, fig:tie-count-the-pulls. Two hydrogen atoms: four pulls and two pushes."""

from _s14_01 import PULL, PUSH, cloud, page, sign

from chb.figlib import WIDE, figure


@figure("s14-01-count-the-pulls", size=(WIDE, 2.3), kind="drawing",
        alt="Two hydrogen atoms, each with one plus in the middle and one minus in its cloud. Four solid lines join a plus with a minus: these are "
            "pulls. Two dashed lines join plus with plus and minus with minus: these are pushes.")
def count(c):
    page(c, WIDE, 2.3)
    a, b, p, q = (2.7, 3.0), (6.1, 3.0), (3.7, 4.2), (5.1, 1.8)
    for m in (a, b):
        cloud(c, m, 1.75)
    for u, v, n in ((a, p, 1), (b, q, 2), (a, q, 3), (b, p, 4)):
        c.segment(u, v, color=PULL, width=1.8)
        t = 0.42 if n < 3 else 0.6
        m = (u[0] + t * (v[0] - u[0]), u[1] + t * (v[1] - u[1]))
        c.circle(m, 0.17, color=PULL, fill="white", width=0.7)
        c.label(m, str(n), pos="center", size="footnotesize", tick=True)
    for u, v, n, t in ((a, b, 5, 0.5), (p, q, 6, 0.27)):
        c.segment(u, v, color=PUSH, width=1.6, dash="dashed")
        m = (u[0] + t * (v[0] - u[0]), u[1] + t * (v[1] - u[1]))
        if n == 5:
            m = (3.75, 3.0)
        c.circle(m, 0.17, color=PUSH, fill="white", width=0.7)
        c.label(m, str(n), pos="center", size="footnotesize", tick=True)
    for m in (a, b):
        sign(c, m, True, 0.24)
    for m in (p, q):
        sign(c, m, False, 0.17)
    c.text((2.7, 0.95), "one atom", pos="center", color="mutedtext")
    c.text((6.1, 5.0), "the other atom", pos="center", color="mutedtext")
    c.segment((8.2, 3.6), (8.8, 3.6), color=PULL, width=1.8)
    c.text((8.9, 3.6), "4 pulls", pos="right", gap=1)
    c.segment((8.2, 2.7), (8.8, 2.7), color=PUSH, width=1.6, dash="dashed")
    c.text((8.9, 2.7), "2 pushes", pos="right", gap=1)
