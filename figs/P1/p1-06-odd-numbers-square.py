"""P1, Chapter 6, fig:orb-odd-numbers-square. 1 + 3 + 5 + 7 dots make a square of 4 times 4."""

from _p1_06 import page

from chb.figlib import figure

COLOUR = ("#6B7280", "#1D4ED8", "#0F6868", "#B3471B")


@figure("p1-06-odd-numbers-square", size=(3.6, 1.95), kind="drawing",
        alt="Sixteen dots in a square of four times four. One dot in the lower left corner, then three dots round it as an "
            "angle, then five, then seven. Labels: s 1, p 3, d 5, f 7. Side lengths 1, 2, 3 and 4 give 1, 4, 9 and 16 dots.")
def odd(c):
    page(c, 9.14, 4.95)
    s, x0, y0 = 1.05, 0.7, 0.7
    count = 0
    for l in range(4):
        cells = [(l, k) for k in range(l + 1)] + [(k, l) for k in range(l)]
        assert len(cells) == 2 * l + 1
        count += len(cells)
        assert count == (l + 1) ** 2
        for i, j in cells:
            c.circle((x0 + s * i, y0 + s * j), 0.24, color=None, fill=COLOUR[l])
        if l:
            e = x0 + s * (l - 0.5)
            c.path([(e, y0 - 0.45), (e, e + y0 - x0), (x0 - 0.45, e + y0 - x0)], color=COLOUR[l], width=0.8, dash="dashed")
        c.text((5.0, y0 + s * l), f"{'spdf'[l]}: {2 * l + 1}", pos="right", gap=0, color=COLOUR[l])
        c.text((6.3, y0 + s * l), f"{count} in the level {l + 1}", pos="right", gap=0)
