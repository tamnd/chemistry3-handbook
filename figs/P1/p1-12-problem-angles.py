"""P1, Chapter 12, fig:mag-problem-angles. Two molecules with measured angles for the problems: ethene and cyclopropane."""

import math

from chb.figlib import FULL, figure

K = 0.0135                               # cm for one pm
CC, CH, HALF = 133.9, 107.0, 117.6 / 2   # the C-H length only places the letters
SIDE, OUT = 150.1, 58.6 * 1.25           # the ring of cyclopropane, and how far out its hydrogen atoms are drawn


def atom(c, p, name):
    c.circle(p, 0.2, fill="white", color=None)
    c.label(p, rf"\mathrm{{{name}}}", pos="center")


def at(a, r, x=0.0, y=0.0):
    return x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))


@figure("p1-12-problem-angles", size=(FULL, 2.5), kind="structure",
        alt="Two drawings. Ethene: two carbon atoms joined by a double line, each with two hydrogen atoms; the angle between "
            "the two C-H bonds is marked 117.6 degrees and the one beside it with a question mark. Cyclopropane: three carbon "
            "atoms in a triangle with angles of 60 degrees; each carries one hydrogen atom in front of the page and one behind "
            "it, and the angle between these two bonds is marked 114.5 degrees.")
def problem_angles(c):
    c.fixed = 1.0
    h = K * CC / 2
    for t in (-0.05, 0.05):
        c.segment((-h, t), (h, t), color="ink", width=1.3)
    for s in (-1, 1):
        for t in (-1, 1):
            q = (s * (h + K * CH * math.cos(math.radians(HALF))), t * K * CH * math.sin(math.radians(HALF)))
            c.segment((s * h, 0), q, color="ink", width=1.3)
            atom(c, q, "H")
        atom(c, (s * h, 0), "C")
    c.arc((h, 0), 0.5, -HALF, HALF, color="ink", width=0.8)
    c.text((h + 0.5, 0), "117.6°", pos="right", gap=3)
    c.arc((-h, 0), 0.45, 3, 180 - HALF, color="ink", width=0.8)
    c.text(at(62, 0.45, -h, 0), "?", pos="above", gap=3)
    c.text((0, 2.05), "ethene", pos="above", gap=2)
    x, y, r = 6.6, -0.25, K * SIDE / math.sqrt(3)
    ring = [at(a, r, x, y) for a in (90, 210, 330)]
    for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
        c.segment(p, q, color="ink", width=1.3)
    for a, p in zip((90, 210, 330), ring, strict=True):
        front, behind = at(a + 32, K * OUT, *p), at(a - 32, K * OUT, *p)
        n = (-math.sin(math.radians(a + 32)) * 0.09, math.cos(math.radians(a + 32)) * 0.09)
        c.polygon([p, (front[0] + n[0], front[1] + n[1]), (front[0] - n[0], front[1] - n[1])], fill="ink", color="ink", width=0.4)
        for k in range(1, 8):
            m = (-math.sin(math.radians(a - 32)) * 0.09 * k / 7, math.cos(math.radians(a - 32)) * 0.09 * k / 7)
            o = (p[0] + k / 7 * (behind[0] - p[0]), p[1] + k / 7 * (behind[1] - p[1]))
            c.segment((o[0] + m[0], o[1] + m[1]), (o[0] - m[0], o[1] - m[1]), color="ink", width=0.8)
        for g in (32, -32):
            atom(c, at(a + g, K * OUT + 0.2, *p), "H")
        atom(c, p, "C")
    c.arc(ring[1], 0.5, 0, 60, color="ink", width=0.8)
    c.text(at(30, 0.5, *ring[1]), "60°", pos="right", gap=2)
    c.text((x + 1.05, ring[0][1] + 0.62), "114.5° between these two", pos="right", gap=2)
    c.text((x, 2.05), "cyclopropane", pos="above", gap=2)
