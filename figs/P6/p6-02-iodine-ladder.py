"""P6, Chapter 2, fig:bol-iodine-ladder. A thousand molecules of iodine at 298.15 K, ten to a dot."""

from _p6_02 import ENERGY, FULL, GREY, MARK, SMALL, WAY, arrow, exp, page, shares, words

from chb.figlib import figure


@figure("p6-02-iodine-ladder", size=(FULL, 2.7), kind="drawing",
        alt="A ladder with six levels. From the lowest one up they have 64, 23, 8, 3, 1 and no dots, for 643, 230, "
            "82, 29, 10 and 4 molecules of a thousand. An arrow marks one step as 213.3 per centimetre or 307 "
            "kelvin.")
def f(c):
    page(c, FULL, 2.7)
    x = exp(-306.9 / 298.15)
    p = [1000 * v for v in shares(range(60), x)]
    assert [round(v) for v in p[:5]] == [643, 230, 82, 29, 10] and round(sum(p[5:])) == 6 and round(x, 3) == 0.357
    y0, step = 1.0, 0.95
    for v in range(6):
        n = round(p[v] / 10)
        y = y0 + step * v
        c.segment((2.6, y), (8.6, y), width=1.0)
        words(c, 2.4, y, str(v), pos="left", size=SMALL, color=GREY)
        for i in range(n):
            row, col = divmod(i, 32)
            c.circle((2.75 + 0.185 * col, y + 0.09 + 0.17 * row), 0.075, color=WAY, width=0.3, fill=WAY, layer=MARK)
        words(c, 8.9, y + 0.1, f"{p[v]:.0f}", pos="right", color=WAY)
    words(c, 2.4, 6.35, "level", pos="left", color=GREY)
    words(c, 8.9, 6.35, "of a thousand", pos="right", color=WAY)
    arrow(c, (1.5, y0), (1.5, y0 + step), color=ENERGY, width=1.4)
    words(c, 11.9, 2.4, "one step:", color=ENERGY)
    words(c, 11.9, 1.9, "213.3 cm⁻¹", color=ENERGY)
    words(c, 11.9, 1.4, "307 K", color=ENERGY)
