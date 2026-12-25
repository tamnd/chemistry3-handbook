"""A3, Chapter 8, fig:ppr-opening. One strip at four times: the front follows the square root of the time, and each colour its share."""

from _a3_08 import BROWN, FIRST, SECOND, THIRD, WATER, field, math, model, oval, page, strip, tint, words

from chb.figlib import FULL, figure

H = 3.6
TIMES = ((0, "at the start"), (1, "after 1 minute"), (5, "after 5 minutes"), (15, "after 15 minutes"))
COLOURS = ((0.30, FIRST), (0.55, THIRD), (0.80, SECOND))


@figure("a3-08-opening-brown-drop", size=(FULL, H), kind="particles",
        alt="Four drawings of one paper strip whose lower end is in water. At the start a brown drop is on the line above the water. After 1 minute it is a brown "
            "streak behind the climbing water. After 5 minutes a blue, a red and an ochre spot stand close together. After 15 minutes the water is 60 mm above the line, and the "
            "three spots are far apart.")
def opening(c):
    page(c, FULL, H)
    scale, y = 0.082, 2.75
    for k, (t, text) in enumerate(TIMES):
        x = 1.75 + 3.3 * k
        front = 60 * math.sqrt(t / 15)
        at = strip(c, x, y, 1.5, scale, wet=front if t else -10, high=72)
        field(c, x - 1.35, 0.95, x + 1.35, at(-10), tint(WATER, 0.75))
        c.segment((x - 1.35, at(-10)), (x + 1.35, at(-10)), color=WATER, width=1.0)
        if t == 0:
            oval(c, x, y, 0.26, 0.24, BROWN, 0.1)
        for share, ink in COLOURS if t else ():
            grown = 1.6 + 1.6 * math.sqrt(t / 15)
            oval(c, x, at(share * front), scale * 1.15 * grown, scale * grown, BROWN if t == 1 else ink, 0.25, ring=ink == SECOND and t == 15, edge=t > 1)
        words(c, x, 0.5, text)
        if t:
            c.arrow((x - 1.0, at(front) - 0.75), (x - 1.0, at(front)), color=WATER, width=1.1)
    words(c, 0.1, 8.85, "the water climbs", WATER, "right")
    model(c, 13.3, 8.85)
