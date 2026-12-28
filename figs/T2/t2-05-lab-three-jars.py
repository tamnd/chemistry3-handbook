"""T2, Chapter 5, fig:cnv-lab-three-jars. One open cup of warm water in air, in still cold water and in moved cold water."""

from _t2 import GREY, HEAT, WATER, flux, words
from _t2_05 import FILL, MARK, page, rect, thermometer, tint

from chb.figlib import FULL, figure


def cup(c, x, y):
    """An open cup with its middle at x and its bottom at y, and a thermometer in it."""
    c.polygon([(x - 0.55, y + 0.05), (x + 0.55, y + 0.05), (x + 0.68, y + 1.75), (x - 0.68, y + 1.75)], fill=tint(HEAT, 0.72), color=None, width=0, layer=MARK)
    c.path([(x - 0.75, y + 2.15), (x - 0.55, y), (x + 0.55, y), (x + 0.75, y + 2.15)], color="ink", width=1.4, layer=MARK)
    thermometer(c, x + 0.2, y + 0.45, 2.6, 0.55)


@figure("t2-05-lab-three-jars", size=(FULL, 2.9), kind="apparatus",
        alt="Three open cups with warm water and a thermometer. The first stands on a cloth. The second stands in a bowl with cold water "
            "that is lower than the water in the cup. In the third bowl a spoon goes round. The arrows of heat grow from the left to the right.")
def views(c):
    page(c, FULL, 2.9)
    y = 1.9
    for i, (name, sub) in enumerate((("in air", "20 minutes"), ("in still water", "5 minutes"), ("in moved water", "5 minutes"))):
        x = 2.0 + 4.6 * i
        rect(c, x - 1.95, y - 0.16, x + 1.95, y, colour=GREY, fill=GREY, k=0.7, width=0.6, layer=FILL)
        b = y + 0.02
        if i:
            c.polygon([(x - 1.38, b + 0.07), (x + 1.38, b + 0.07), (x + 1.63, b + 1.35), (x - 1.63, b + 1.35)], fill=tint(WATER, 0.72), color=None, width=0, layer=FILL)
            c.path([(x - 1.8, b + 2.2), (x - 1.36, b), (x + 1.36, b), (x + 1.8, b + 2.2)], color=WATER, width=1.6)
        cup(c, x, b + (0.07 if i else 0))
        size = (0.35, 0.55, 0.62)[i]
        for s in (1, -1):
            for h in (0.45, 0.95):
                flux(c, (x + s * 0.7, b + h), (x + s * (0.75 + size), b + h), "heat", width=(0.8, 1.4, 1.9)[i])
        words(c, x, 6.85, name)
        words(c, x, 1.3, sub, colour="mutedtext")
    # the spoon in the third bowl, and its way round
    x, b = 11.2, y + 0.02
    c.segment((x + 1.95, b + 3.2), (x + 1.42, b + 0.75), color="ink", width=1.8, layer=MARK)
    c.circle((x + 1.36, b + 0.5), 0.17, fill=GREY, color="ink", width=0.8, layer=MARK)
    words(c, 6.7, 0.6, "a cloth under everything, and the cup stays open", colour="mutedtext")
    words(c, 1.0, 5.4, "42 °C", colour=HEAT)
    words(c, 4.95, 5.4, "15 °C", colour=WATER)
    words(c, 9.55, 5.4, "15 °C", colour=WATER)
    c.segment((4.95, 5.15), (5.35, b + 1.2), color=WATER, width=0.6)
    c.segment((9.55, 5.15), (9.95, b + 1.2), color=WATER, width=0.6)
    c.segment((1.0, 5.15), (1.6, b + 1.5), color=HEAT, width=0.6, layer=MARK)
