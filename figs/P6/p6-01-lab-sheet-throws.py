"""P6, Chapter 1, fig:thr-lab-sheet. The sheet of the lab with its first throw filled in."""

from _p6_01 import BACK, FULL, GREY, SMALL, WAY, page, pl, words

from chb.figlib import figure


@figure("p6-01-lab-sheet-throws", size=(FULL, 2.75), kind="drawing",
        alt="Left: a list with twenty lines, and only the first has a number, 13. Right: an axis for the number of "
            "dots from 6 to 24, with one cross above 13.")
def f(c):
    page(c, FULL, 2.75)
    first = "917400297550473688139849165156"
    assert sum(int(d) % 2 == 0 for d in first) == 13
    words(c, 0.2, 6.55, "throw: dots", pos="right")
    for i in range(20):
        x, y = 0.25 + 1.75 * (i // 10), 5.85 - 0.52 * (i % 10)
        c.text((x + 0.4, y), f"{i + 1}", pos="center", size=SMALL, tick=True)
        c.segment((x + 0.75, y - 0.17), (x + 1.45, y - 0.17), color=GREY, width=0.7)
    c.text((1.35, 5.9), "13", pos="center", color=WAY)
    f = pl.Frame(c, (5.5, 24.8), (0, 7), box=(4.6, 1.6, 12.8, 5.9))
    f.axes("", "", xticks=range(6, 25, 3), yticks=(), grid=False, over=0.15)
    for k in range(6, 25):
        c.tick(f(k, 0), (0, 1), length=2)
        for j in range(7):
            c.path([f(k - 0.5, j), f(k + 0.5, j), f(k + 0.5, j + 1), f(k - 0.5, j + 1)], closed=True, color="light", width=0.5, layer=BACK)
    x, y = f(13, 0.5)
    c.segment((x - 0.13, y - 0.16), (x + 0.13, y + 0.16), color=WAY, width=1.6)
    c.segment((x - 0.13, y + 0.16), (x + 0.13, y - 0.16), color=WAY, width=1.6)
    words(c, 8.7, 0.6, "number of dots; one cross for each throw")
