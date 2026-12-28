"""M2, Chapter 7, fig:rtb-circle. A polygon with ten corners stands on one corner in a circle, and the heights of its corners are the levels."""

from _m2_bands import (
    BACK,
    BAND,
    EMPTY,
    FULL,
    FULLC,
    MARK,
    figure,
    ladder,
    limits,
    math,
    page,
    ring,
    say,
)


@figure("m2-07-circle-gives-levels", size=(FULL, 3.1), kind="drawing",
        alt="A circle with a polygon of ten corners that stands on one corner. Thin lines go from the corners to the right to a column of levels: one at the "
            "bottom, four pairs and one at the top. The numbers beside them are 2, 1.618, 0.618, minus 0.618, minus 1.618 and minus 2 times beta. The radius "
            "of the circle is 2 beta.")
def circle(c):
    page(c, FULL, 3.1)
    n, x, y, s = 10, 4.3, 3.95, 1.45
    r = 2 * s
    c.circle((x, y), r, color=BAND, width=1.3, fill="#F5F1FD", layer=BACK)
    p = [(x + r * math.sin(2 * math.pi * j / n), y - r * math.cos(2 * math.pi * j / n)) for j in range(n)]
    c.polygon(p, color="ink", width=1.4)
    limits(c, 0.95, 13.0, y, s, names=None)
    c.path([(x, y), p[7]], color=BAND, width=1.2, arrow="->")
    c.label(((x + p[7][0]) / 2, (y + p[7][1]) / 2), r"2|\beta|", pos="above", gap=3, color=BAND, halo=True)
    for j in range(n):
        ink = FULLC if p[j][1] < y else EMPTY
        c.circle(p[j], 0.12, color=None, fill=ink, layer=MARK)
        if j <= n // 2:
            c.segment(p[j], (9.0 if j % (n // 2) else 9.4, p[j][1]), color="muted", width=0.6, dash="dotted", layer=BACK)
    ladder(c, 9.95, y, s, ring(n), electrons=n, w=0.65)
    for j, name in enumerate(("2", "1.618", "0.618", "{-}0.618", "{-}1.618", "{-}2")):
        c.label((11.0, y - 2 * s * math.cos(2 * math.pi * j / n)), r"\alpha " + ("+ " if j < 3 else "- ") + name.replace("{-}", "") + r"\beta", pos="right", gap=3, size="footnotesize",
                halo=True)
    say(c, x, 0.45, "ten corners")
    say(c, 9.95, 0.45, "ten levels")
