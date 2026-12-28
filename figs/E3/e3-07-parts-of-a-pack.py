"""E3, Chapter 7, fig:oil-pack. Four parts of a pack and what each of them keeps away."""

from _e3_07 import FAT, FAT_LIGHT, FULL, GREY, INK, RAD, bottle, figure, lines, math, nitrogen, oil, oxygen, page, panel, tint, words


@figure("e3-07-parts-of-a-pack", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four panels. A brown bottle turns light away. A bottle with a tight wall stops oxygen from outside. A bag has "
            "molecules of nitrogen over the food. A bottle that is filled to the top has no room for air.")
def pack(c):
    page(c, FULL, 2.75)
    names = (("brown glass", "or a can"), ("a tight wall",), ("nitrogen in", "the space"), ("filled to", "the top"))
    away = ("light", "new oxygen", "oxygen inside", "air inside")
    for k in range(4):
        x0 = 0.15 + 3.33 * k
        x = x0 + 1.55
        panel(c, x0, 0.9, x0 + 3.1, 5.55)
        lines(c, x, 6.2, names[k])
        words(c, x, 0.45, away[k], color=RAD)
        if k == 0:
            bottle(c, x + 0.35, 1.3, 3.2, 1.2, 0.8, color="#78350F", glass=tint("#78350F", 0.55), oil="#D9A441")
            for y in (2.2, 2.9, 3.6):
                c.arrow((x0 + 0.2, y + 0.35), (x0 + 1.15, y), color="#CA8A04", width=1.4)
                c.arrow((x0 + 1.15, y - 0.08), (x0 + 0.3, y - 0.3), color="#CA8A04", width=0.9)
        elif k == 1:
            bottle(c, x + 0.35, 1.3, 3.2, 1.2, 0.8, color=INK, width=2.6)
            for y, a in ((1.9, 10), (2.7, 60), (3.6, -30)):
                oxygen(c, x0 + 0.55, y, 0.14, a)
                c.arrow((x0 + 0.8, y), (x0 + 1.18, y), color=RAD)
        elif k == 2:
            c.rounded_rect(x - 1.05, 1.35, x + 1.05, 4.85, 0.25, fill="white", color=GREY, width=1.4)
            for px, py, a in ((-0.6, 1.8, 10), (0.1, 1.75, -15), (0.65, 1.9, 20), (-0.3, 2.2, -5), (0.4, 2.35, 12)):
                c.path([(x + px + 0.3 * math.cos(math.radians(t)) , py + 0.13 * math.sin(math.radians(t)) + 0.1 * math.sin(math.radians(a))) for t in range(0, 361, 20)], fill=FAT_LIGHT, color=FAT, width=0.9)
            for px, py, a in ((-0.6, 3.1, 20), (0.2, 3.3, 70), (0.7, 2.95, -20), (-0.3, 3.9, -40), (0.5, 4.2, 15), (-0.65, 4.45, 60)):
                nitrogen(c, x + px, py, 0.13, a)
        else:
            bottle(c, x, 1.3, 3.2, 1.2, 1.0)
