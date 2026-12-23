"""P4, Chapter 4, fig:ste-check-ring. A ring with five known constants, for a check question."""

from _p4_04 import BACK, FORWARD, GREY, WIDE, np, page

from chb.figlib import figure

AB, BA, BC, CB, CA = 1.0, 0.50, 0.40, 0.40, 0.25       # 1/s, invented
assert abs(AB * BC * CA / (BA * CB) - 0.50) < 1e-12


def side(c, p, q, there, back):
    p, q = np.array(p), np.array(q)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    for a, b, s, words, color in ((p, q, 1, there, FORWARD), (q, p, -1, back, BACK)):
        d = u if s > 0 else -u
        c.arrow(tuple(a + 0.55 * d + 0.12 * s * n), tuple(b - 0.55 * d + 0.12 * s * n), color=color, width=1.3)
        c.label(tuple((p + q) / 2 + 0.55 * s * n), words, pos="center", color=color)


@figure("p4-04-check-ring", size=(WIDE, 1.95), kind="mechanism",
        alt="A triangle with A at the top, B at the right and C at the left. A to B 1.0, B to A 0.50. B to C 0.40, C to B 0.40. C to A 0.25, and A to C has a question mark.")
def ring(c):
    page(c, WIDE, 1.95)
    a, b, d = (5.4, 4.45), (8.3, 1.1), (2.5, 1.1)
    side(c, a, b, "1.0", "0.50")
    side(c, b, d, "0.40", "0.40")
    side(c, d, a, "0.25", "?")
    for p, n in ((a, "A"), (b, "B"), (d, "C")):
        c.circle(p, 0.38, n=48, width=1.0, color=GREY, fill="white")
        c.label(p, rf"\mathrm{{{n}}}", pos="center")
