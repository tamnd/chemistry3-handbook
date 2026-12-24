"""P6, Chapter 6, fig:oph-timeline. From the first cold heats to the two hydrogens."""

from _p6_06 import ENERGY, EVEN, FACTOR, FULL, GREY, MARK, MEASURED, SMALL, page, words

from chb.figlib import figure

ROWS = ((1912, MEASURED, 1, 0.0, ("1912, Arnold Eucken", "measures cold hydrogen:", "the turning goes to sleep")),
        (1927, FACTOR, 1, -2.1, ("1927, Friedrich Hund", "two groups of levels,", "but one sum for both")),
        (1927, EVEN, -1, -2.3, ("1927, David Dennison", "two gases that do not mix:", "the curve fits")),
        (1929, ENERGY, 1, 0.35, ("1929, Berlin", "para hydrogen is made", "and found")))


@figure("p6-06-timeline-1912-to-1929", size=(FULL, 2.6), kind="drawing",
        alt="A line of years from 1910 to 1930. 1912: Eucken measures cold hydrogen. 1912 to 1926: many tries, no curve that fits. "
            "1927: Hund has two groups of levels but one sum. 1927: Dennison has two gases, and the curve fits. 1929: para "
            "hydrogen is made.")
def f(c):
    page(c, FULL, 2.6)

    def x(year):
        return 1.0 + 0.53 * (year - 1910)
    y = 3.0
    c.segment((0.7, y), (12.4, y), width=1.2, arrow="->")
    for year in range(1910, 1931, 5):
        c.segment((x(year), y - 0.1), (x(year), y + 0.1), width=0.9)
        words(c, x(year), y - 0.4, str(year), size=SMALL)
    c.segment((x(1912), y + 0.32), (x(1926.4), y + 0.32), color=GREY, width=3.0)
    words(c, x(1919.0), y + 0.7, "many tries, and no curve that fits", size=SMALL, color=GREY)
    for year, color, side, shift, rows in ROWS:
        a = x(year)
        b = a + shift
        end = y + (1.9 if side > 0 else -1.05)
        c.path([(a, y), (a, y + side * 0.95) if side > 0 else (a, y - 0.65), (b, end)], color=color, width=0.9)
        c.circle((a, y), 0.11, color=color, fill=color, layer=MARK)
        for i, s in enumerate(rows):
            top = end + 1.3 if side > 0 else end - 0.3
            words(c, b, top - 0.45 * i, s, **({"size": SMALL} if i else {"color": color}))
