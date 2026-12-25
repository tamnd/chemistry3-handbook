"""P6, Preface, fig:p6-two-books. A book of levels, a book of heat, and a bridge of counted squares."""

from _p6 import ENERGY, FACTOR, GREY, MANY, STORE, STRUT, WAY, page, square, tint
from _p6_00 import W

from chb.figlib import FULL, figure


def book(c, x0, y0, x1, y1, ink):
    c.rounded_rect(x0 - 0.14, y0 - 0.14, x1 + 0.14, y1 + 0.14, 0.12, fill=tint(ink, 0.55), color=ink, width=1.2)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color=GREY, width=0.8)


@figure("p6-00-two-books", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Two books. The left one shows three ladders of levels, for H2, HD and D2, and the words levels of one molecule. The right one shows a thermometer, a gauge and the constant 3.28 at 296.8 K. "
            "Between them stands a bridge of small squares of paper, some of them with a mark, with the words count the ways.")
def books(c):
    page(c, FULL, 2.5)
    book(c, 0.5, 0.9, 4.2, 5.3, WAY)
    book(c, W - 4.2, 0.9, W - 0.5, 5.3, ENERGY)
    c.text((2.35, 5.85), STRUT + "levels of one molecule", size="small", color=WAY, gap=0)
    c.text((W - 2.35, 5.85), STRUT + "heat of a whole sample", size="small", color=ENERGY, gap=0)
    for k, (name, step) in enumerate((("H_2", 1.0), ("HD", 0.753), ("D_2", 0.504))):
        x = 1.15 + 1.2 * k
        c.text((x, 1.25), rf"$\mathrm{{{name}}}$", size="small", gap=0)
        for j in range(8):
            y = 1.75 + 0.27 * step * j * (j + 1)
            if y < 5.1:
                c.segment((x - 0.4, y), (x + 0.4, y), color=WAY, width=1.1)
    x = W - 3.45
    c.rounded_rect(x - 0.13, 2.5, x + 0.13, 4.95, 0.12, fill="white", color=GREY, width=1.0)
    c.segment((x, 2.45), (x, 4.0), color=ENERGY, width=2.4)
    c.circle((x, 2.35), 0.24, fill=ENERGY, color=None)
    u, v = W - 1.75, 3.75
    c.circle((u, v), 0.85, fill=tint(STORE, 0.9), color=GREY, width=1.2)
    for a, b in ((-0.68, 0.0), (-0.48, 0.48), (0.0, 0.68), (0.48, 0.48), (0.68, 0.0)):
        c.segment((u + a, v + b), (u + 1.13 * a, v + 1.13 * b), color=GREY, width=1.0)
    c.arrow((u - 0.16, v - 0.22), (u + 0.32, v + 0.44), color="ink", width=1.4)
    c.text((W - 2.35, 1.55), "$K = 3.28$ at 296.8 K", size="small", gap=0)
    marks = "101100110100101101001110"
    a, n = 0.42, 10
    left = 4.2 + 0.14
    step = (W - 2 * left) / n
    assert step > a
    for i in range(n):
        s = (i + 0.5) / n
        lift = 1.65 + 1.5 * 4 * s * (1 - s)
        for r in range(2):
            square(c, left + i * step + (step - a) / 2, lift + 0.5 * r, marks[(i + r * n) % len(marks)] == "1", a=a, colour=(MANY if r else FACTOR))
    c.text((W / 2, 4.75), STRUT + "count the ways", size="small", color=MANY, gap=0)
    c.text((W / 2, 1.9), STRUT + "one factor, one sum", size="small", color=FACTOR, gap=0)
