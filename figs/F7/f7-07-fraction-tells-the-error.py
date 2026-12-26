"""F7, Chapter 7, fig:apt-line. The results of right and wrong work on a line of numbers."""

from _f7_07 import AMMONIA, DARK, RIGHT, WRONG, apart, page, row

from chb.figlib import FULL, figure

LINES = (("no error", (12, 0, 2), True), ("a class counted once", (12, 0, 2), False), ("an atom forgotten", (12, 0, 1), True), ("a turn gets 1", (12, 1, 2), True))


@figure("f7-07-fraction-tells-the-error", size=(FULL, 2.5), kind="drawing",
        alt="Four lines of numbers from 0 to 5. Without an error the three results sit on 1, 3 and 4. When a class is counted once, two results lie at a third and at two thirds between the marks. With a forgotten atom two results lie half way. With a wrong number for the turns all three lie at thirds.")
def line(c):
    page(c, FULL, 2.5)
    x0, unit = 4.35, 1.72
    for i, (word, x, weigh) in enumerate(LINES):
        y = 5.35 - 1.35 * i
        c.text((0.1, y), word, pos="right", gap=0)
        c.segment((x0 - 0.2, y), (x0 + 5 * unit + 0.2, y), color=DARK, width=1.1)
        for k in range(6):
            c.segment((x0 + k * unit, y - 0.14), (x0 + k * unit, y + 0.14), color=DARK, width=1.3)
            if i == 3:
                c.text((x0 + k * unit, y - 0.45), str(k), size="small")
        for n, r in zip(apart("C3v", x, weigh), AMMONIA, strict=True):
            good = n.denominator == 1
            p = (x0 + float(n) * unit, y)
            c.circle(p, 0.15, fill=RIGHT if good else "white", color=RIGHT if good else WRONG, width=2.0)
            c.label((p[0], y + 0.45), row(r), pos="center", size="small", color=RIGHT if good else WRONG)
