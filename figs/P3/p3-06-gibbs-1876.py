"""P3, Chapter 6, fig:gib-gibbs-1876. The way of a paper into the world, as a line of years."""

from _p3_06 import BIG, FREE, GREY, HEAT, STOCK, WORK, dot, page, say

from chb.figlib import FULL, figure

H = 2.7
THINGS = ((1839, ["1839", "born in", "New Haven"], STOCK, 1, 0.0), (1869, ["1869", "Massieu finds", "one function"], GREY, 1, -0.3), (1876, ["1876 and 1878", "the paper,", "in two parts"], FREE, -1, -0.2),
          (1891, ["1891", "in German,", "by Ostwald"], WORK, 1, -0.2), (1899, ["1899", "in French,", "by Le Chatelier"], WORK, -1, -0.2), (1903, ["1903", "died in", "New Haven"], STOCK, 1, 0.1),
          (1906, ["1906", "the collected", "papers"], HEAT, -1, 1.35))


@figure("p3-06-gibbs-1876", size=(FULL, H), kind="drawing",
        alt="A line of years from 1835 to 1910. 1839 Gibbs is born in New Haven. 1869 Massieu finds one function. 1876 and 1878 the paper comes out in two parts. 1891 it appears in German by Ostwald, 1899 in French by "
            "Le Chatelier. 1903 Gibbs dies in New Haven. 1906 the collected papers come out.")
def years(c):
    page(c, FULL, H)
    at = lambda y: 0.5 + (y - 1835) * (BIG - 1.1) / 75
    mid = 3.35
    c.arrow((0.1, mid), (BIG - 0.1, mid), color=STOCK, width=1.4)
    for y in range(1840, 1911, 10):
        c.segment((at(y), mid - 0.1), (at(y), mid + 0.1), color=STOCK, width=0.7)
    c.segment((at(1876), mid), (at(1878), mid), color=FREE, width=4)
    for y, words, col, side, dx in THINGS:
        x = at(y)
        dot(c, (x, mid), col, 0.12)
        if y == 1876:
            dot(c, (at(1878), mid), col, 0.12)
        c.segment((x, mid + side * 0.15), (x + dx * 0.6, mid + side * 0.85), color=col, width=0.8)
        for k, w in enumerate(words):
            h = mid + 2.1 - 0.42 * k if side > 0 else mid - 1.15 - 0.42 * k
            say(c, max(x + dx, 0.85), h, w, col if k == 0 else "ink", size="" if k == 0 else "footnotesize")
