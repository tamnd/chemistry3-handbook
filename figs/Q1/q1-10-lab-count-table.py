"""Q1, Chapter 10, fig:ion-lab-table. The table of the lab with its first row filled in."""

from _q1_10 import INK, ION, NARROW, SQUARE, cut, figure, math, page, text, tint

H = 2.8
A = 0.625
D = ION.cloud("half", 2.5)
ONE, TWO = (round(1000 * cut(D, A * (i + 0.5), A / 2), 1) for i in range(2))
RING = round(math.pi * A**3, 3)
assert (ONE, TWO, RING, round(RING * (ONE + TWO), 1)) == (28.6, 67.7, 0.767, 73.9)
HEAD = (("row",), ("ring", "(cubic bohr)"), ("square 1",), ("square 2",), ("both", "squares"), ("ring times", "both"))
WIDE = (1.1, 2.6, 2.1, 2.1, 2.1, 2.5)


@figure("q1-10-lab-count-table", size=(NARROW, H), kind="drawing",
        alt="An empty table with seven rows and the columns row, ring, square 1, square 2, both squares, and ring times both. The first row is filled in: 0.767, 28.6, 67.7, 96.3 and 73.9. The other rows have only their volumes.")
def table(c):
    page(c, NARROW, H)
    x = [0.12 + sum(WIDE[:i]) for i in range(len(WIDE) + 1)]
    top, h, head = 6.85, 0.66, 1.0
    y = [top - head - h * j for j in range(9)]
    c.path([(x[0], top - head), (x[-1], top - head), (x[-1], top), (x[0], top)], closed=True, color=None, fill="#EEF2F7", layer=0)
    c.path([(x[0], y[1]), (x[-1], y[1]), (x[-1], y[0]), (x[0], y[0])], closed=True, color=None, fill=tint(SQUARE, 0.88), layer=0)
    for a in x:
        c.segment((a, y[7]), (a, top), color="light", width=0.8)
    for b in (top, *y[:8]):
        c.segment((x[0], b), (x[-1], b), color="light", width=0.8)
    for i, words in enumerate(HEAD):
        for j, w in enumerate(words):
            text(c, (x[i] + x[i + 1]) / 2, top - head / 2 + 0.2 * (len(words) - 1) - 0.4 * j, w, gap=0)
    for j in range(7):
        cells = [str(j + 1), f"{math.pi * A**3 * (2 * j + 1):.3f}"]
        if j == 0:
            cells += [f"{ONE:.1f}", f"{TWO:.1f}", f"{ONE + TWO:.1f}", f"{RING * (ONE + TWO):.1f}"]
        for i, w in enumerate(cells):
            text(c, (x[i] + x[i + 1]) / 2, (y[j] + y[j + 1]) / 2, w, SQUARE if j == 0 and i > 1 else INK, gap=0)
    text(c, x[0], 0.6, "add the last column, double it, divide by 1000:", pos="right", gap=0)
    c.segment((x[5], 0.4), (x[6], 0.4), color=INK, width=0.7)
