"""T4, Chapter 9, fig:crk-soot-in-a-tube. A tube cut across on its first day and after some weeks, with a layer that is too thick."""

from _t4_09 import FULL, SOOT, arrow, figure, page, says, tint, words

H = 2.7
WALL, GAS_ = "#7C2D12", "#FDF3EC"


@figure("t4-09-soot-in-a-tube", size=(FULL, H), kind="drawing",
        alt="Two rings, a tube cut across. On the first day the gas fills the whole inside, and heat comes in through the steel. After some weeks a black "
            "layer lies inside the steel, the room for the gas is smaller, and less heat gets through.")
def views(c):
    page(c, FULL, H)
    for k, x in enumerate((3.3, 9.6)):
        y = 3.15
        c.circle((x, y), 1.9, fill=tint("#D9480F", 0.45 if k == 0 else 0.2), color=WALL, width=1.2)
        if k:
            c.circle((x, y), 1.55, fill=tint(SOOT, 0.15), color=SOOT, width=0.8)
        c.circle((x, y), 1.55 if k == 0 else 1.0, fill=GAS_, color=WALL if k == 0 else SOOT, width=1.0)
        words(c, x, y, "gas")
        words(c, x, 6.25, "on the first day" if k == 0 else "after some weeks")
        for u, v in ((-1, 0), (1, 0)):
            end = 1.25 if k == 0 else 1.72
            arrow(c, [(x + 2.75 * u, y + 2.75 * v), (x + end * u, y + end * v)], "energy")
        words(c, x - 2.75, y + 0.4, "heat", colour="#B91C1C")
    words(c, 6.45, 5.2, "steel")
    c.path([(5.98, 5.1), (4.75, 4.35)], color="ink", width=0.8, arrow="->")
    words(c, 11.95, 5.35, "soot", colour=SOOT)
    c.path([(11.55, 5.25), (10.5, 4.15)], color=SOOT, width=0.8, arrow="->")
    words(c, 9.6, 0.85, "less room, hotter steel")
    says(c, 13.2, 0.3, "drawn without a scale")
