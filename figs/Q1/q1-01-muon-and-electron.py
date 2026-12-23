"""Q1, Chapter 1, fig:col-muon. Hydrogen and the atom of a proton and a muon at one scale, and the second one 186 times as large."""

from _q1 import GREY, MINUS, PLUS, STRUT, page, tint
from _q1_01 import A0, cloud, nucleus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MU = 206.768 * 1836.153 / (206.768 + 1836.153)
assert round(MU, 1) == 185.8 and round(A0 / MU, 3) == 0.285


@figure("q1-01-muon-and-electron", size=(FULL, 2.5), kind="particles", aspect="auto",
        alt="Left, a cloud of dots for hydrogen with a length of 53 picometres, and next to it, at the same scale, a single small dot "
            "for the atom with a muon. Two thin lines lead from this dot to a picture on the right, 186 times as large: again a "
            "cloud, with a length of 0.285 picometres.")
def muon(c):
    page(c, FULL, 2.5)
    a = 0.62
    p, d, q = (2.3, 3.55), (5.4, 3.55), (10.7, 3.55)
    cloud(c, p, a, n=450, seed=3)
    nucleus(c, p, 0.08, sign=False)
    c.point(d, color=MINUS, r=1.1)
    c.circle(q, 2.15, color=GREY, width=0.8, fill="white")
    for s in (1, -1):
        c.segment((d[0] + 0.05, d[1] + 0.05 * s), (q[0] - 0.7, q[1] + 2.03 * s), color=tint(GREY, 0.3), width=0.6)
    cloud(c, q, a, n=450, seed=4, out=3.0, color=MINUS)
    nucleus(c, q, 0.08, sign=False)
    for x, word in ((p[0], "53 pm"), (q[0], "0.285 pm")):
        ph.dimension(c, (x - 0.95, 1.8), (x - 0.95 + a, 1.8), None)
        c.text((x - 0.95 + a + 0.08, 1.8), word, pos="right", gap=0, size="footnotesize")
    c.text((p[0], 0.75), STRUT + "proton and electron", pos="center", color=PLUS)
    c.text((d[0] - 0.1, 2.6), "proton and muon", pos="center", size="footnotesize", color=MINUS)
    c.text((q[0], 0.75), STRUT + "the point, 186 times as large", pos="center", color=MINUS)
