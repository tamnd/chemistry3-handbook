"""P3, Chapter 4, fig:one-carnot-1824. Sadi Carnot, and his picture of falling heat."""

from _p3_04 import GREY, HEAT, STOCK, WATER, WORK, bath, flow, page, say, tint

from chb.figlib import WIDE, figure, photo

COLOURS = "real"   # dark mode of the site keeps them
H = 2.9


@figure("p3-04-carnot-1824", size=(WIDE, H), kind="photograph",
        alt="Left: a portrait of a young man in a uniform with bright buttons. Right: two small drawings. Water falls from a high place to a low one and turns a wheel. "
            "Heat falls from a hot bath to a cold one and does work on the way.")
def carnot(c):
    page(c, WIDE, H)
    photo.show(c, photo.read("photos/sadi-carnot-1813"), 5.2, at=(0.05, 7.2), credit=False)
    x = 7.1
    c.polygon([(5.75, 6.75), (x - 0.2, 6.75), (x - 0.2, 6.35), (5.75, 6.35)], fill=tint(WATER, 0.6), color=None)
    c.polygon([(x - 0.2, 6.75), (x + 0.02, 6.75), (x + 0.02, 4.9), (x - 0.2, 4.9)], fill=tint(WATER, 0.6), color=None)
    c.polygon([(x - 0.4, 4.95), (9.9, 4.95), (9.9, 4.55), (x - 0.4, 4.55)], fill=tint(WATER, 0.6), color=None)
    c.circle((x + 0.62, 5.65), 0.55, color=STOCK, fill="white", width=1.2)
    for k in range(4):
        dx, dy = ((1, 0), (0, 1), (0.707, 0.707), (0.707, -0.707))[k]
        c.segment((x + 0.62 - 0.55 * dx, 5.65 - 0.55 * dy), (x + 0.62 + 0.55 * dx, 5.65 + 0.55 * dy), color=GREY, width=0.7)
    flow(c, (x + 1.25, 5.65), (x + 2.6, 5.65), 1, 1, WORK, 0.12)
    say(c, x + 1.9, 5.85, "work", WORK, "above")
    say(c, 5.75, 4.45, "water falls", pos="below right", gap=1)
    bath(c, 5.75, 9.9, 3.0, "hot", True, 0.5)
    bath(c, 5.75, 9.9, 0.75, "cold", False, 0.5)
    flow(c, (x, 2.75), (x, 1.0), 1, 1, HEAT, 0.16)
    flow(c, (x + 0.3, 1.95), (x + 1.75, 1.95), 1, 1, WORK, 0.12)
    say(c, x + 1.05, 2.12, "work", WORK, "above")
    say(c, 5.75, 0.45, "heat falls", pos="below right", gap=1)
