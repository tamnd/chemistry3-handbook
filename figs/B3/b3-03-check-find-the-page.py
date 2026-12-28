"""B3, Chapter 3, fig:pkg-check-page. Four beads on a thread with three pages of ten letters, to scale: a bead 11 nm wide, a page 3.3 nm long, a searcher of 5 nm."""

import math

from _b3 import DNA, PHOSPHORUS, page, tint
from _b3_01 import words
from _b3_03 import RED, bead
from chb.figlib import FULL, figure

R = 0.86                                         # cm for 5.5 nm
LETTERS = 3.32 / 5.5 * R


@figure("b3-03-check-find-the-page", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="A thread with four beads. A red page P lies on the free thread between the first two beads. Q lies on the front of the third bead. R lies where the thread leaves the fourth bead. A round searcher, a little wider than a page is long, stands above.")
def find(c):
    page(c, FULL, 1.65)
    y, xs = 1.5, [1.65 + 3.25 * k for k in range(4)]
    ends = [((x - 1.06 * R, y + 0.45 * R), (x + 1.06 * R, y - 0.45 * R)) for x in xs]
    pieces = [((0.15, y + 0.2), ends[0][0]), *[(ends[k][1], ends[k + 1][0]) for k in range(3)], (ends[3][1], (13.35, y - 0.2))]
    for p, q in pieces:
        c.segment(p, q, color=DNA, width=5)
    for x in xs:
        bead(c, x, y, R, width=5)

    def mark(pts, name, spot):
        c.path(pts, color="white", width=7.4)
        c.path(pts, color=RED, width=5)
        words(c, *spot, rf"\textbf{{{name}}}", colour=RED)
    p, q = pieces[1]
    u = LETTERS / 2 / math.dist(p, q)
    mark([(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t) for t in (0.5 - u, 0.5 + u)], "P", ((p[0] + q[0]) / 2 - 0.35, y + 0.5))

    def turn(x, a, b):
        return [(x + 1.06 * R * math.sin(t), y + 0.3 * R * (1 - t / math.pi)) for t in (a + (b - a) * k / 10 for k in range(11))]
    w = LETTERS / (1.06 * R)
    mark(turn(xs[2], -w / 2, w / 2), "Q", (xs[2], y + 0.95))
    mark(turn(xs[3], 2.5 * math.pi - w - 0.4, 2.5 * math.pi - 0.4), "R", (xs[3] + 0.62, y - 0.92))
    c.circle((4.9, 3.35), 2.5 / 5.5 * R, fill=tint(PHOSPHORUS, 0.7), color=PHOSPHORUS, width=1.2)
    words(c, 5.45, 3.35, "a searcher", "right", PHOSPHORUS)
