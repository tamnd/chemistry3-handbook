"""T4, Chapter 9, fig:crk-mild-and-hard. Heptane after a short and after a longer stay: which products grow and which shrink."""

from _t4_09 import FULL, GOOD, GREY, HEPTANE, WRONG, figure, page, says, tint, words

H = 3.2


@figure("t4-09-mild-and-hard", size=(FULL, H), kind="graph",
        alt="Pairs of bars for five products of heptane after 0.1 and 0.2 seconds. Ethene grows from 56.3 to 61.3 percent, methane from 9.1 to 12.0 and "
            "benzene from 0.7 to 1.1. Propene falls from 14.1 to 12.7 and butadiene from 4.2 to 3.9.")
def views(c):
    page(c, FULL, H)
    x0, k = 2.7, 0.125
    for i, name in enumerate(("ethene", "methane", "benzene", "propene", "butadiene")):
        y = 6.55 - 1.17 * i
        a, b = HEPTANE[name]
        ink = GOOD if b > a else WRONG
        words(c, x0 - 0.2, y, name, pos="left")
        for v, yy, light in ((a, y + 0.2, 0.75), (b, y - 0.2, 0.3)):
            c.polygon([(x0, yy - 0.18), (x0 + k * v, yy - 0.18), (x0 + k * v, yy + 0.18), (x0, yy + 0.18)], fill=tint(ink, light), color=ink, width=0.8)
            words(c, x0 + k * v + 0.12, yy, f"{v}", pos="right")
        words(c, 13.0 if i == 0 else 8.0, y, "more" if b > a else "less", pos="left", colour=ink)
    c.segment((x0, 1.35), (x0, 7.1), color="ink", width=1.0)
    for y, light, name in ((4.0, 0.75, "after about 0.1 s"), (3.45, 0.3, "after about 0.2 s")):
        c.polygon([(9.1, y - 0.15), (9.5, y - 0.15), (9.5, y + 0.15), (9.1, y + 0.15)], fill=tint(GREY, light), color=GREY, width=0.8)
        words(c, 9.65, y, name, pos="right")
    words(c, 2.7, 7.5, r"\% by mass of the heptane", pos="right")
    says(c, 13.2, 0.4, "measured at 820 °C")
