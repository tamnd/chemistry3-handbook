"""T2, Chapter 3, fig:cdc-three-things. A steel spoon, a wooden spoon and a cloth on one table, each with a thermometer."""

from _t2_03 import BACK, CLOTH, COLD, FULL, HEAT, STEEL, WOOD, degrees, figure, hand, math, page, rect, says, thermometer, tint, words


def spoon(c, x, y, colour, k):
    c.path([(x - 0.15, y - 0.12), (x + 1.7, y - 0.09), (x + 1.7, y + 0.09), (x - 0.15, y + 0.12)], closed=True, fill=tint(colour, k), color=colour, width=1.1)
    c.path([(x + 1.65 + 0.55 * (1 - math.cos(a / 20 * 2 * math.pi)), y + 0.36 * math.sin(a / 20 * 2 * math.pi)) for a in range(20)], closed=True,
           fill=tint(colour, k), color=colour, width=1.1, smooth=True)


@figure("t2-03-three-things-one-temperature", size=(FULL, 2.75), kind="drawing",
        alt="A steel spoon, a wooden spoon and a folded cloth lie on a table. A thermometer on each of them says 20 degrees. Under them "
            "stand the words of the hand: cold, neutral, warm.")
def views(c):
    page(c, FULL, 2.75)
    rect(c, 0.3, 2.0, 13.3, 3.6, colour=WOOD, fill=WOOD, k=0.86, width=1.0, layer=BACK)
    for x, name, says_ in ((0.75, "steel spoon", "cold"), (5.3, "wooden spoon", "neutral"), (9.85, "cloth", "warm")):
        if name == "cloth":
            rect(c, x + 0.05, 2.35, x + 2.6, 3.3, colour=CLOTH, fill=CLOTH, k=0.6, width=1.1)
            c.segment((x + 0.05, 2.65), (x + 2.6, 2.65), color=CLOTH, width=0.7)
            c.segment((x + 0.05, 2.95), (x + 2.6, 2.95), color=CLOTH, width=0.7)
        else:
            spoon(c, x, 2.8, STEEL if "steel" in name else WOOD, 0.55 if "steel" in name else 0.35)
        words(c, x + 1.35, 6.5, name)
        thermometer(c, x + 1.0, 2.95, 3.0, 0.45, "20 °C")
        words(c, x + 1.35, 0.9, "“" + says_ + "”", colour=HEAT if says_ == "warm" else COLD if says_ == "cold" else "ink")
    words(c, 0.3, 1.5, "what the hand says:", pos="right", colour="mutedtext")
