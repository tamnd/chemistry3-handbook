"""F2, Chapter 1, fig:rsk-one-deadly. The two cases of the example: once in 1000 years a death, and each week a small cut."""

from _f2_01 import HOT, SKIN, STEEL, tint

from chb.figlib import FULL, figure


@figure("f2-01-one-deadly-five-small", size=(FULL, 2.05), panels=2, kind="drawing",
        alt="Two grids. A: a thousand small squares, one for each year, and one of them is black: one death. B: fifty-two squares, one for each week of one year, and "
            "there is a plaster on each of them.")
def one_deadly(a, b):
    a.view(-0.2, 40.2, -0.5, 25.5)
    a.caption = "1000 years, one death"
    n = 0
    for i in range(40):
        for j in range(25):
            on = (i, j) == (27, 15)
            n += on
            a.polygon([(i + 0.12, j + 0.12), (i + 0.88, j + 0.12), (i + 0.88, j + 0.88), (i + 0.12, j + 0.88)], fill="ink" if on else tint(STEEL, 0.72), color=None)
    assert n == 1
    a.circle((27.5, 15.5), 1.9, color=HOT, width=1.4)
    b.view(-0.2, 40.2, -0.5, 25.5)
    b.caption = "one year, 52 small cuts"
    for i in range(13):
        for j in range(4):
            x, y, k = 3.05 * i + 1.7, 6.4 * j + 2.9, 3.0
            b.rounded_rect(x - 0.44 * k, y - 0.95 * k, x + 0.44 * k, y + 0.95 * k, 0.2, fill=tint(STEEL, 0.85), color=None)
            b.rounded_rect(x - 0.2 * k, y - 0.66 * k, x + 0.2 * k, y + 0.66 * k, 0.18 * k, fill=tint(SKIN, 0.3), color=SKIN, width=0.6)
            b.polygon([(x - 0.2 * k, y - 0.2 * k), (x + 0.2 * k, y - 0.2 * k), (x + 0.2 * k, y + 0.2 * k), (x - 0.2 * k, y + 0.2 * k)], fill="white", color=SKIN, width=0.5)
