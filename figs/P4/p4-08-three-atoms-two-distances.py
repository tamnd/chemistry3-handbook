"""P4, Chapter 8, fig:pas-three-atoms-two-distances. Three hydrogen atoms in a row at the start, on the way and at the end."""

from _p4_08 import FORMED, FULL, GREY, PASS, SMALL, USED, ball, bond, np, page, text

from chb.figlib import figure

W, H = 0.9 * FULL, 2.55
SCALE = 1 / 36                                          # cm for one pm
ROWS = (("start", 190, 74), ("on the way", 93, 93), ("end", 74, 190))


def dim(c, x0, x1, y, color, words):
    c.arrow((x0, y), (x1, y), color=color, width=0.8, both=True)
    for x in (x0, x1):
        c.segment((x, y - 0.13), (x, y + 0.13), color=color, width=0.8)
    c.label(((x0 + x1) / 2, y), words, pos="below", color=color, gap=3)


@figure("p4-08-three-atoms-two-distances", size=(W, H), kind="structure",
        alt="Three rows, each with three hydrogen atoms on a line. At the start the distance a from the first to the middle atom is large, and b from the middle to the last "
            "is short. On the way both are equal. At the end a is short and b is large.")
def atoms(c):
    page(c, W, H)
    for (name, a, b), y in zip(ROWS, (5.55, 3.4, 1.25), strict=True):
        x1 = 6.7 + (a - b) * SCALE / 2
        x0, x2 = x1 - a * SCALE, x1 + b * SCALE
        text(c, 0.2, y, name, "muted", "right", gap=0)
        near = a == b
        for p, q, d, k in ((x0, x1, a, FORMED), (x1, x2, b, USED)):
            if d < 80 or near:
                bond(c, p, q, y, k, "dashed" if near else "solid", 2.4)
        for x in (x0, x1, x2):
            ball(c, x, y, 0.36, PASS if near else GREY)
        dim(c, x0, x1, y - 0.62, FORMED, "a")
        dim(c, x1, x2, y - 0.62, USED, "b")
