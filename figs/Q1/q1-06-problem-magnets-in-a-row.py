"""Q1, Chapter 6, fig:spi-problem-magnets-in-a-row. From z to x with one, two and six magnets."""

from _q1_06 import FULL, INK, SQUARE, beam, magnet, page, share, stop, text

from chb.figlib import figure

H = 3.2
assert [round(1000 * share(90 / n) ** n) for n in (1, 2, 6)] == [500, 729, 902]


@figure("q1-06-problem-magnets-in-a-row", size=(FULL, H), kind="apparatus",
        alt="Three rows. 1000 atoms enter each row. The first row has one magnet at 90 degrees, the second two magnets at 45 and 90 degrees, the third six magnets at 15, 30, 45, 60, 75 and 90 degrees. After each row stands a question mark.")
def rows(c):
    page(c, FULL, H)
    for y, n in ((6.6, 1), (4.05, 2), (1.5, 6)):
        text(c, 0.15, y + 0.2, "1000", INK, "right", gap=0)
        xs = [2.4 + 1.72 * i for i in range(n)]
        beam(c, (1.05, y), (xs[0] - 0.55, y))
        for i, x in enumerate(xs):
            magnet(c, x, y, 90 * (i + 1) / n, w=1.0, h=1.2, name=f"{90 * (i + 1) // n}°")
            end = xs[i + 1] - 0.55 if i + 1 < n else x + 1.35
            beam(c, (x + 0.53, y + 0.3), (end, y + 0.3))
            c.segment((x + 0.53, y - 0.32), (x + 0.82, y - 0.32), color=SQUARE, width=1.6)
            stop(c, x + 0.84, y - 0.32, 0.3)
        text(c, xs[-1] + 1.42, y + 0.3, "?", INK, "right", gap=2, size="large")
