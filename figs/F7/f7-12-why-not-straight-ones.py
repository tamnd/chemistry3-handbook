"""F7, Chapter 12, fig:brk-straight. A straight molecule bends to both sides, and a half turn carries one bent shape into the other."""

from _f7 import mark
from _f7_10 import lobe
from _f7_12 import DARK, MIRROR, TURN, ball, bond, line, page, paint, plot

from chb.figlib import FULL, figure


@figure("f7-12-why-not-straight-ones", size=(FULL, 2.9), kind="structure",
        alt="Left, three pictures of a molecule with three atoms on an upright line. In the first one the middle atom has moved to the left, in the second the molecule is straight, in the third the middle atom has moved to the right. A side cloud with a plus and a minus lobe sits on the middle atom, and in the third picture its signs are exchanged. A bent arrow with the sign of a half turn leads from the first to the third. Right, the energies of two levels over the shift q: each curve is the same on both sides and flat in the middle.")
def straight(c):
    page(c, FULL, 2.9)
    for x, b, s in ((1.3, -0.3, 1), (3.9, 0, 1), (6.5, 0.3, -1)):
        v = (0, 0, 1.0, (x, 3.3))
        c.segment((x, 5.55), (x, 1.05), color="#94A3B8", width=0.9, dash="dash dot")
        mid, ends = (0, b, 0), ((0, -b / 2, 1.5), (0, -b / 2, -1.5))
        parts = []
        for e in ends:
            parts += bond(c, v, mid, e, lift=-0.4) + ball(c, v, e, 0.24, fill="#DC2626", edge=DARK)
        parts += lobe(c, v, mid, (0, 1, 0), 1.0, s) + lobe(c, v, mid, (0, -1, 0), 1.0, -s)
        paint(parts + ball(c, v, mid, 0.16, fill="#64748B", edge=DARK, lift=5))
        c.label((x, 0.5), ("-q", "0", "q")[(b > 0) + (b >= 0)], pos="center")
    pts = [(1.3 + 5.2 * k / 30, 5.75 + 0.9 * (1 - (2 * k / 30 - 1) ** 2)) for k in range(31)]
    c.path(pts[:-1], color=TURN, width=1.5)
    c.arrow(pts[-3], pts[-1], color=TURN, width=1.5)
    mark(c, (3.9, 6.98), 2, r=0.2)
    p = plot(c, (8.6, 1.0), (12.7, 6.2), (-1.2, 1.2), (-0.5, 1.6), "q", "E")
    line(c, p, lambda q: 0.35 + 0.95 * q * q, -1.05, 1.05, color=MIRROR)
    line(c, p, lambda q: 0.35 + 0.25 * q * q, -1.05, 1.05, color=TURN)
