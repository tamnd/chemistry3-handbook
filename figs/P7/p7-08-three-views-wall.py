"""P7, Chapter 8, fig:wal-three-views-wall. The wall of a cell: what you see, what the particles do, what the symbols say."""

from _p7 import CATION, GREY, STRUT, page, tint, vessel
from _p7_08 import FAT, MARK, chloride, places, potassium, wall, water

from chb.figlib import FULL, figure


@figure("p7-08-three-views-wall", size=(FULL, 2.9), kind="drawing",
        alt="Three pictures side by side. The first: a tube, the fibre, lies in a dish of salt water. The second: a wall with two doors. Many potassium ions "
            "are inside on the left and few outside on the right. Along the wall stand four minus signs inside and four plus signs outside. The "
            "third: the potential is flat and low inside, rises in the wall, and is flat and higher outside.")
def views(c):
    page(c, FULL, 2.9)
    low, high = 1.5, 6.3
    # (a) a fibre in a dish
    water(c, 0.3, 2.3, 4.0, 4.6)
    vessel(c, 0.3, 2.3, 4.0, 5.1)
    c.rounded_rect(0.75, 3.05, 3.55, 3.65, 0.3, color="ink", width=1.1, fill=tint(FAT, 0.7))
    c.text((2.15, 3.35), STRUT + "fibre")
    c.text((2.15, 4.15), STRUT + "salt water")
    # (b) ions at the wall
    x0, x1 = 4.75, 8.65
    a, b = 6.75, 7.05
    water(c, x0, low, a, high)
    water(c, b, low, x1, high)
    wall(c, a, low, b, high, doors=(2.75, 5.05))
    edge = [(a - 0.28, y) for y in (1.85, 3.65, 4.15, 5.95)]
    for x, y in edge:
        chloride(c, x, y, 0.13)
        potassium(c, 2 * (a + b) / 2 - x, y, 0.13)
    for x, y in places(13, x0 + 0.2, low + 0.2, a - 0.62, high - 0.2, 0.52, 3):
        potassium(c, x, y, 0.13)
    for x, y in places(2, b + 0.75, low + 0.4, x1 - 0.25, high - 0.4, 1.2, 4):
        potassium(c, x, y, 0.13)
    c.arrow((a - 0.35, 2.75), (b + 0.5, 2.75), color=CATION, width=1.2, layer=MARK)
    c.arrow((b + 0.35, 5.05), (a - 0.5, 5.05), color=CATION, width=1.2, layer=MARK)
    c.text(((x0 + a) / 2, high), STRUT + "inside", pos="above", gap=1)
    c.text(((b + x1) / 2, high), STRUT + "outside", pos="above", gap=1)
    # (c) the potential
    u0, u1 = 9.85, 13.15
    p, q = 11.35, 11.7
    c.path([(p, low), (q, low), (q, high), (p, high)], closed=True, color=None, fill=tint(FAT, 0.45))
    c.segment((u0, low), (u0, high), width=0.8)
    c.segment((u0, low), (u1, low), width=0.8)
    c.path([(u0, 2.6), (p, 2.6), (q, 5.3), (u1, 5.3)], color="accent", width=2.2)
    c.text((u0 - 0.1, (low + high) / 2), r"$\varphi$", pos="left", gap=1)
    c.text(((u0 + p) / 2, high), STRUT + "inside", pos="above", gap=1)
    c.text(((q + u1) / 2 + 0.05, high), STRUT + "outside", pos="above", gap=1)
    c.segment((q, 2.6), (12.75, 2.6), color=GREY, width=0.7, dash="dashed")
    c.arrow((12.5, 5.2), (12.5, 2.65), width=1.0)
    c.text((12.45, 3.95), r"$\Delta\varphi$", pos="left", gap=2)
    for x, words in ((2.15, "(a) what you see"), ((x0 + x1) / 2, "(b) what the particles do"), ((u0 + u1) / 2 - 0.1, "(c) what the symbols say")):
        c.text((x, 0.75), STRUT + words)
