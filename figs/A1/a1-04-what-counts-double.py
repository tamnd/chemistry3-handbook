"""A1, Chapter 4, fig:spc-counts-double. Five ions of citric acid, counted as particles and counted as charges."""

from _a1_04 import GREY, STRUT, TITRANT, form, page

from chb.figlib import FULL, figure

IONS = (1, 2, 1, 3, 2)
assert len(IONS) == 5 and sum(IONS) == 9


@figure("a1-04-what-counts-double", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Five ions in a row, with the digits 1, 2, 1, 3 and 2. In the first line below, each has one tally mark, five in all. In the second line, each has as many "
            "minus signs as charges, nine in all.")
def five(c):
    page(c, FULL, 1.95)
    xs = [4.2 + 1.75 * k for k in range(5)]
    c.text((0.1, 3.95), STRUT + "five ions", pos="right")
    c.text((0.1, 2.4), STRUT + "How many particles?", pos="right", color="mutedtext")
    c.text((0.1, 0.85), STRUT + "How many charges?", pos="right", color="mutedtext")
    for x, k in zip(xs, IONS, strict=True):
        form(c, x, 3.95, k, 0.36)
        c.segment((x, 2.1), (x, 2.7), color="ink", width=2.0)
        for j in range(k):
            y = 0.85 + 0.38 * (j - (k - 1) / 2)
            c.circle((x, y), 0.165, n=24, fill="#F9DCC4", color=TITRANT, width=0.7)
            c.segment((x - 0.08, y), (x + 0.08, y), color="ink", width=1.1)
    for y in (3.2, 1.65):
        c.segment((0.1, y), (13.36, y), color="light", width=0.7)
    c.text((12.6, 2.4), "5", size="large")
    c.text((12.6, 0.85), "9", size="large", color=TITRANT)
    c.text((12.6, 3.95), STRUT + "sum", color=GREY)
