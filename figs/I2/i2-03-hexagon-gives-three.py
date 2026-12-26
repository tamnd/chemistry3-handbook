"""I2, Chapter 3, fig:cis-hexagon-three. Two B on a flat hexagon, in three ways."""

from _i2_03 import forms, hexagon, page, panel

from chb.figlib import FULL, figure

WAYS = (((0, 1), "next to each other", 6), ((0, 2), "one place between", 6), ((0, 3), "across", 3))


@figure("i2-03-hexagon-gives-three", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="Three flat hexagons with a metal in the middle, four A and two B. The B are next to each other, 6 pairs; with one place between them, 6 pairs; "
            "across from each other, 3 pairs.")
def hexagon_gives_three(c):
    page(c, FULL, 2.05)
    assert sorted(n for _, n, _ in forms("MA4B2", "hexagon")[0]) == [3, 6, 6]
    for k, (pair, words, n) in enumerate(WAYS):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 5.1)
        hexagon(c, x, 3.2, "M", ["B" if i in pair else "A" for i in range(6)], s=1.35)
        c.text((x, 1.0), r"\strut " + words, gap=0)
        c.text((x, 0.45), rf"\strut {n} of the 15 pairs", gap=0, color="mutedtext")
