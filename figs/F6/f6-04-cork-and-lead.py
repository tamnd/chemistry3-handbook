"""F6, Chapter 4, fig:phg-cork. The balance of Guyton in air and in water: four lead cubes and a strip of cork between two of them."""

from _f6_04 import FULL, GLASS, GREY, INK, METAL, SOURCE, WATER, WOOD, box, figure, page, say, tint


@figure("f6-04-cork-and-lead", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two balances. On each side of each balance hang two lead cubes. On the left side a strip of cork is between the cubes. "
            "In air the left side is down, with the words 6 grains heavier. In water the left side is up, and 28 grains must be "
            "added on this side.")
def cork_and_lead(c):
    page(c, FULL, 2.95)
    for x0, name, tip in ((0.1, "in air", 0.28), (6.8, "in water", -0.28)):
        x, water = x0 + 3.28, name == "in water"
        c.rounded_rect(x0, 0.1, x0 + 6.56, 7.35, 0.12, color=GREY, width=0.8, fill="white")
        say(c, x, 6.98, rf"\textbf{{{name}}}", size="normalsize")
        if water:
            box(c, x0 + 0.3, 1.35, x0 + 6.26, 4.75, tint(WATER, 0.75), None)
            c.path([(x0 + 0.3, 5.1), (x0 + 0.3, 1.35), (x0 + 6.26, 1.35), (x0 + 6.26, 5.1)], color=GLASS, width=1.4)
            c.segment((x0 + 0.3, 4.75), (x0 + 6.26, 4.75), color=WATER, width=1.2)
        c.segment((x, 5.95), (x, 6.6), color=METAL, width=2.4)
        a, b = (x - 1.75, 5.95 - tip), (x + 1.75, 5.95 + tip)
        c.segment(a, b, color=INK, width=2.0)
        c.circle((x, 5.95), 0.09, n=20, color=INK, fill="white", width=0.9)
        for side, (px, py) in (("cork", a), ("", b)):
            y = py - 3.15
            thick = 0.24 if side else 0.05
            c.segment((px, py), (px, y + 1.2 + thick), color=GREY, width=0.9)
            box(c, px - 0.32, y, px + 0.32, y + 0.6, tint(METAL, 0.25), METAL, 1.0)
            if side:
                box(c, px - 0.42, y + 0.6, px + 0.42, y + 0.6 + thick, "#D8A25E", WOOD, 0.9)
                say(c, px + 0.6, y + 0.72, "cork", pos="right", color=WOOD)
            box(c, px - 0.32, y + 0.6 + thick, px + 0.32, y + 1.2 + thick, tint(METAL, 0.25), METAL, 1.0)
        s = -1 if not water else 1
        c.arrow((a[0] - 0.8, 3.2 - 0.5 * s), (a[0] - 0.8, 3.2 + 0.5 * s), color=SOURCE, width=1.9)
        say(c, x, 0.82, "The side with the cork goes down," if not water else "The side with the cork goes up.")
        say(c, x, 0.4, "6 grains too heavy." if not water else "It needs 28 grains more.", color=SOURCE)
