"""E1, Chapter 8, fig:lau-builder-views. A builder in three views: the lather, the exchange of ions, and the count of the charges."""

from _e1 import ion, page, tint, water
from _e1_08 import STRUT, cup

from chb.figlib import FILL, FULL, figure

NA, CA, WALL = "#B45309", "#86198F", "#475569"
IN, OUT = 3, 6
assert 2 * IN == OUT


@figure("e1-08-builder-views", size=(FULL, 2.6), kind="three-views",
        alt="What you see: soap in hard water gives grey flakes and hardly any foam, and with a builder it gives a thick foam. What the particles do: three "
            "calcium ions go into a block of zeolite and six sodium ions come out. What the symbols say: three times two is six times one.")
def views(c):
    page(c, FULL, 2.6)
    for x, t in ((2.2, "what you see"), (7.0, "what the particles do"), (11.5, "what the symbols say")):
        c.text((x, 6.25), STRUT + t)
    for x, foam in ((0.4, 0), (2.5, 1)):
        cup(c, x, 1.75, 1.5, 3.3, 0.6)
        if foam:
            for j in range(4):
                for i in range(6):
                    c.circle((x + 0.05 + 0.27 * i + 0.1 * (j % 2), 3.86 + 0.23 * j), 0.15, color="muted", width=0.6, fill="white")
        else:
            for i in range(3):
                c.circle((x + 0.3 + 0.4 * i, 3.83), 0.11, color="muted", width=0.6, fill="white")
            for i in range(14):
                u, v = x + 0.15 + (0.37 * i) % 1.25, 1.95 + (0.61 * i) % 1.65
                c.path([(u, v), (u + 0.13, v + 0.05), (u + 0.17, v - 0.04), (u + 0.04, v - 0.08)], closed=True, color="muted", width=0.5, fill="#C9CED6")
    for x, a, b in ((1.15, "soap", "only"), (3.25, "soap and", "a builder")):
        c.text((x, 1.25), STRUT + a)
        c.text((x, 0.83), STRUT + b)
    c.text((2.2, 0.25), STRUT + "in hard water", color="mutedtext")
    water(c, 4.75, 0.7, 9.25, 5.8, skin=False)
    c.path([(5.0, 1.0), (6.9, 1.0), (6.9, 5.5), (5.0, 5.5)], closed=True, color=WALL, width=1.2, fill=tint(WALL, 0.85), layer=FILL)
    c.text((5.95, 5.15), STRUT + "zeolite")
    for k in range(IN):
        y = 4.45 - 1.28 * k
        c.arrow((8.45, y), (6.05, y), color=CA, width=1.1)
        ion(c, (8.75, y), r"\mathrm{Ca^{2+}}", r=0.29, colour=CA)
        for s in (0.0, 0.55):
            ion(c, (5.45 + s * 0.02, y + 0.0 - s), r"\mathrm{Na^{+}}", r=0.26, colour=NA)
        c.arrow((5.78, y - 0.55), (8.2, y - 0.55), color=NA, width=1.1)
    c.text((7.0, 0.3), STRUT + "3 go in, 6 come out", color="mutedtext")
    c.label((11.5, 4.9), r"\mathrm{Na_{6}Z} + 3\,\mathrm{Ca^{2+}}", pos="center")
    c.arrow((11.5, 4.5), (11.5, 3.85), width=1.1)
    c.label((11.5, 3.45), r"\mathrm{Ca_{3}Z} + 6\,\mathrm{Na^{+}}", pos="center")
    c.label((11.5, 2.2), r"3 \times 2 = 6 \times 1", pos="center")
    c.text((11.5, 1.7), STRUT + "6 plus charges go in,")
    c.text((11.5, 1.28), STRUT + "6 come out")
    c.text((11.5, 0.3), STRUT + "Z: walls of the zeolite", color="mutedtext")
