"""Q1, Chapter 2, fig:box-check-area. Four windows of one fifth of the length over the squares of the first two functions."""

from _q1_02 import FULL, INK, SQUARE, chance, frame, page, psi, text, tint, under

from chb.figlib import FILL, figure

H = 2.3
WINDOWS = (("A", 1, 0.4), ("B", 1, 0.1), ("C", 2, 0.4), ("D", 2, 0.15))
assert [round(chance(j, a, a + 0.2), 3) for _, j, a in WINDOWS] == [0.387, 0.142, 0.049, 0.351]


@figure("q1-02-check-area", size=(FULL, H), kind="graph",
        alt="Four graphs with a window of one fifth of the box. A: level 1, window from 0.4 to 0.6. B: level 1, window from 0.1 to 0.3. C: level 2, window from 0.4 to 0.6. D: level 2, window from 0.15 to 0.35.")
def windows(c):
    page(c, FULL, H)
    for i, (name, j, a) in enumerate(WINDOWS):
        x0 = 0.55 + 3.25 * i
        f = frame(c, (0, 1), (0, 2.1), (x0, 0.85, x0 + 2.75, 4.3))
        f.axes("", "", "", "", xticks=(0, 0.5, 1), yticks=(), over=(0.12, 0.2))
        c.path([f(a, 0), f(a + 0.2, 0), f(a + 0.2, 2.1), f(a, 2.1)], closed=True, color=None, fill=tint(INK, 0.93), layer=FILL)
        g = lambda x: psi(j, x) ** 2
        under(c, f, g, a, a + 0.2, k=0.6)
        f.curve(g, 0, 1, color=SQUARE, width=1.8)
        for x in (a, a + 0.2):
            c.segment(f(x, 0), f(x, 2.1), color=INK, width=0.9)
        text(c, x0 + 1.4, 5.35, name, INK, size="normalsize")
        text(c, x0 + 1.4, 4.8, f"level {j}", INK)
