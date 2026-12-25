"""P6, Chapter 7, fig:keq-why-four. Three ways to glue four halves, and the four corners of a large heap."""

from _p6_07 import FULL, GREY, KIND, MANY, SMALL, WAY, page, pair, rect, tint, words

from chb.figlib import figure


@figure("p6-07-why-four", size=(FULL, 2.7), kind="drawing",
        alt="Left: three rows with two cards each. H1 H2 with D1 D2, then H1 D1 with H2 D2, then H1 D2 with H2 D1. The last two rows give "
            "two cards HD. Right: a square with a left half and a right half. Its four equal corners are HH, HD, DH and DD.")
def f(c):
    page(c, FULL, 2.7)
    words(c, 3.2, 6.35, "four halves: three ways")
    for i, ((a, b), (u, v), s) in enumerate(((("H", "H"), ("D", "D"), "no HD"), (("H", "D"), ("H", "D"), "two HD"),
                                             (("H", "D"), ("H", "D"), "two HD"))):
        y = 5.2 - 1.55 * i
        n = ((("1", "2"), ("1", "2")), (("1", "1"), ("2", "2")), (("1", "2"), ("2", "1")))[i]
        for x, two, nn in ((1.35, (a, b), n[0]), (3.45, (u, v), n[1])):
            for k in range(2):
                color = KIND[two[k]]
                rect(c, x - 0.8 + 0.8 * k, y - 0.4, x + 0.8 * k, y + 0.4, color=color, fill=color, k=0.93 if two[k] == "H" else 0.62, width=0.9)
                words(c, x - 0.4 + 0.8 * k, y, f"{two[k]}$_{nn[k]}$", color=color)
        words(c, 4.65, y, s, pos="right", color=GREY if not i else "ink")
    c.segment((6.55, 0.4), (6.55, 6.5), color=GREY, width=0.5)
    words(c, 10.0, 6.35, "a large heap: four equal corners")
    x0, y0, a = 8.35, 0.85, 1.95
    for i, u in enumerate("HD"):
        for j, v in enumerate("HD"):
            c.path([(x0 + a * i, y0 + a * (1 - j)), (x0 + a * (i + 1), y0 + a * (1 - j)), (x0 + a * (i + 1), y0 + a * (2 - j)),
                    (x0 + a * i, y0 + a * (2 - j))], closed=True, width=0.9, fill=tint(GREY, 0.8) if u != v else "white")
            pair(c, x0 + a * (i + 0.5), y0 + a * (1.5 - j) + 0.12, u + v, a=0.6)
            words(c, x0 + a * (i + 0.5), y0 + a * (1.5 - j) - 0.6, "one quarter", size=SMALL, color=GREY)
        words(c, x0 + a * (i + 0.5), y0 + 2 * a + 0.3, u, color=(WAY, MANY)[i])
        words(c, x0 - 0.3, y0 + a * (1.5 - i), u, color=(WAY, MANY)[i])
    words(c, x0 + a, 0.42, "sideways: left half, upright: right half", size=SMALL, color=GREY)
