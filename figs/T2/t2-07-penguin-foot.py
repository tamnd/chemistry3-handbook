"""T2, Chapter 7, fig:hxr-penguin-foot. The vessels in the leg of a bird as an exchanger, with invented temperatures."""

from _t2_07 import BACK, COLD, FILL, FULL, GREY, HEAT, MARK, arrow, figure, flux, oval, page, rect, says, tint, words


@figure("t2-07-penguin-foot", size=(FULL, 3.3), kind="drawing",
        alt="Left: a penguin stands on ice. Right: its leg enlarged. A vessel with warm blood goes down from 39 over 25 to 6 degrees, a vessel beside it goes up from 3 over 22 to 36 degrees. "
            "Wavy arrows of heat go from the first to the second. The foot stands on ice at 0 degrees.")
def views(c):
    page(c, FULL, 3.3)
    dark = "#334155"
    c.path([(0.2, 1.25), (5.2, 1.25), (5.2, 0.75), (0.2, 0.75)], closed=True, color=COLD, fill=tint(COLD, 0.85), width=0.8, layer=BACK)
    oval(c, (2.6, 3.7), 1.25, 2.1, dark, 0.1)
    oval(c, (2.75, 3.45), 0.85, 1.7, dark, width=0.6, fill="#FFFFFF")
    c.circle((2.6, 6.2), 0.72, fill=tint(dark, 0.1), color=dark, width=1.0)
    c.polygon([(3.25, 6.35), (4.0, 6.1), (3.25, 6.0)], fill="#E9A23B", color="#B8640B", width=0.8)
    c.circle((2.85, 6.35), 0.09, fill="#FFFFFF", color="#FFFFFF", width=0.5, layer=MARK)
    c.path([(1.42, 4.8), (0.85, 3.6), (1.0, 2.9), (1.5, 3.4)], closed=True, fill=tint(dark, 0.1), color=dark, width=1.0, smooth=True)
    for a in (2.1, 3.1):
        c.polygon([(a - 0.15, 1.75), (a + 0.15, 1.75), (a + 0.55, 1.27), (a - 0.35, 1.27)], fill="#E9A23B", color="#B8640B", width=0.8)
    c.circle((3.12, 1.55), 0.55, color=GREY, width=1.0, layer=MARK)
    c.segment((3.4, 2.05), (6.2, 7.3), color=GREY, width=0.7, dash="dashed")
    c.segment((3.45, 1.1), (6.2, 0.8), color=GREY, width=0.7, dash="dashed")
    rect(c, 6.2, 0.8, 11.0, 7.3, colour=GREY, fill="#E9A23B", k=0.88, width=0.9, layer=BACK)
    rect(c, 6.2, 0.35, 11.0, 0.8, colour=COLD, fill=COLD, k=0.8, width=0.8, layer=BACK)
    words(c, 8.6, 0.57, "ice, 0 °C")
    n = 14
    for i in range(n):
        y = 1.7 + 5.4 * i / n
        rect(c, 7.2, y, 7.95, y + 5.4 / n, colour=None, fill=HEAT, k=0.85 - 0.6 * i / n, width=0, layer=FILL)
        rect(c, 9.25, y, 10.0, y + 5.4 / n, colour=None, fill=HEAT, k=0.9 - 0.6 * i / n, width=0, layer=FILL)
    c.path([(7.2, 7.1), (7.2, 1.15), (10.0, 1.15), (10.0, 7.1)], color=HEAT, width=1.0)
    c.path([(7.95, 7.1), (7.95, 1.7), (9.25, 1.7), (9.25, 7.1)], color=HEAT, width=1.0)
    arrow(c, (7.57, 6.6), (7.57, 5.3), HEAT)
    arrow(c, (7.57, 3.4), (7.57, 2.1), HEAT)
    arrow(c, (9.62, 2.1), (9.62, 3.4), COLD)
    arrow(c, (9.62, 5.3), (9.62, 6.6), COLD)
    for y in (2.4, 3.6, 4.8, 6.0):
        flux(c, (8.05, y), (9.15, y), "heat")
    for y, a, b in ((6.7, "39 °C", "36 °C"), (4.3, "25 °C", "22 °C"), (1.95, "6 °C", "3 °C")):
        words(c, 7.1, y, a, pos="left", colour=HEAT)
        words(c, 10.1, y, b, pos="right", colour=COLD)
    words(c, 11.2, 5.5, ["blood goes", "down on the", "left and up", "on the right"], pos="right", colour="mutedtext")
    words(c, 11.2, 3.0, ["the heat stays", "in the body"], pos="right", colour="mutedtext")
    says(c, 13.3, 0.1, "invented numbers")
