"""F7, Chapter 12, fig:brk-spring. A slope on both sides, a spring, and their sum with a valley on each side."""

from _f7_12 import GREEN, MIRROR, SIX, TURN, WRONG, line, marble, page, paint, plot, six

from chb.figlib import FULL, figure

A, K = 2.0, 4.0


@figure("f7-12-slope-and-spring", size=(FULL, 3.4), kind="graph",
        alt="The energy over the shift q for A = 2 and k = 4. Two broken lines fall from the middle to both sides, a broken curve for the spring rises on both sides. Their sum has a corner that points up at q = 0 and a valley at q = minus 0.5 and at q = 0.5, each 0.5 deep. The distance from the middle is marked A over k, the depth A squared over 2k. Under the axis are a flat, a regular and a long octahedron.")
def spring(c):
    page(c, FULL, 3.4)
    p = plot(c, (1.6, 2.35), (10.9, 8.05), (-1.2, 1.2), (-1.55, 1.2), "q", "E")

    def e(q):
        return -A * abs(q) + K * q * q / 2
    line(c, p, lambda q: K * q * q / 2, -0.75, 0.75, color=GREEN, width=1.3, dash="dashed")
    line(c, p, lambda q: -A * abs(q), -0.75, 0.75, color=MIRROR, width=1.3, dash="dashed", n=151)
    line(c, p, e, -1.18, 1.18, color=TURN, width=2.6, n=237)
    q0, gain = A / K, A * A / (2 * K)
    assert abs(e(q0) + gain) < 1e-12 and e(0.4) > e(q0) < e(0.6)
    for s in (1, -1):
        marble(c, p(s * q0, -gain))
    c.label(p(q0, 0.14), "A/k", pos="center", size="small")
    c.arrow(p(q0, 0), p(q0, -gain + 0.1), color=WRONG, width=1.2, both=True)
    c.label((p(q0, 0)[0] + 0.12, p(0, -0.22)[1]), "A^2/2k", pos="right", gap=0, size="small", color=WRONG)
    c.label(p(0.9, 1.05), r"\tfrac12 kq^2", pos="center", size="small", color=GREEN)
    c.label(p(0.9, -1.4), r"-A|q|", pos="center", size="small", color=MIRROR)
    for q in (-1, 0, 1):
        places = tuple(tuple(x * (1 + (0.24 * q if a[2] else -0.12 * q)) for x in a) for a in SIX)
        paint(six(c, (28, 20, 0.72, (p(0.5 * q, 0)[0], 1.15)), places, r=0.17))
