"""Q1, Chapter 2, fig:box-error-level-as-place. Left a room with electrons at the floor and at the ceiling, crossed out. Right the squares of the functions 1 and 4 along one line."""

from _q1_02 import FULL, INK, SQUARE, WALL, cross, electron, frame, hard, page, psi, text, under

from chb.figlib import figure

H = 2.7


@figure("q1-02-error-level-as-place", size=(FULL, H), kind="graph",
        alt="Left, crossed out: a room with one ball near the floor, named level 1, and one under the ceiling, named level 4. Right: two times the same line of the box from 0 to 1 nanometre. Over the upper one the square of level "
            "4 has four hills, over the lower one the square of level 1 has one hill.")
def place(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 0.7, 5.7, 1.0, 6.2
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=WALL, width=2.4)
    electron(c, 2.6, y0 + 0.35, r=0.28)
    electron(c, 2.6, y1 - 0.35, r=0.28)
    text(c, 3.0, y0 + 0.35, "level 1", INK, "right", gap=2)
    text(c, 3.0, y1 - 0.35, "level 4", INK, "right", gap=2)
    cross(c, x0 + 0.2, y0 + 0.2, x1 - 0.2, y1 - 0.2)
    text(c, (x0 + x1) / 2, 0.5, "wrong", INK)
    for j, base in ((4, 3.95), (1, 1.0)):
        f = frame(c, (0, 1), (0, 2.1), (7.3, base, 11.9, base + 1.95))
        g = lambda x, j=j: psi(j, x) ** 2
        hard(c, 7.3, 11.9, base, base + 2.2, w=0.22)
        under(c, f, g, 0, 1, n=200)
        f.curve(g, 0, 1, color=SQUARE, width=1.8)
        text(c, 12.2, base + 1.0, f"level {j}", INK, "right", gap=2)
    text(c, 9.6, 0.5, "right: the same line, two times", INK)
