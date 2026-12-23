"""E1, Chapter 6, fig:pan-ladder. A scale of temperatures for a coated pan, with the limits that two authorities give."""

from _e1 import page
from _e1_06 import HOT, tint

from chb.figlib import FILL, FULL, MARK, figure

STEPS = ((100, "water boils", "ink"), (150, "a pan for an egg", "ink"), (260, "above this the coating begins to break down (poison centre)", HOT),
         (327, "the chains of PTFE melt", "ink"), (360, "harmful gases, without smoke (BfR)", HOT))


@figure("e1-06-line-at-260", size=(0.95 * FULL, 2.75), kind="drawing",
        alt="An upright scale from 0 to 400 degrees Celsius. Marks: 100 water boils, 150 a pan for an egg, 260 the coating begins to break down, by the poison "
            "centre, 327 the chains of PTFE melt, 360 harmful gases without smoke, by the German institute. The part below 260 is green and the "
            "part above it is red. A bracket says that food with water in it holds the pan low.")
def ladder(c):
    page(c, 0.95 * FULL, 2.75)

    def y(t):
        return 0.45 + 5.9 * t / 400

    x = 1.6
    for a, b, colour in ((0, 260, "#5A9A12"), (260, 400, HOT)):
        c.path([(x, y(a)), (x + 0.42, y(a)), (x + 0.42, y(b)), (x, y(b))], closed=True, color=None, fill=tint(colour, 0.6), layer=FILL)
    c.path([(x, y(0)), (x + 0.42, y(0)), (x + 0.42, y(400)), (x, y(400))], closed=True, color="ink", width=0.8, layer=MARK)
    for t in (0, 100, 200, 300, 400):
        c.segment((x - 0.12, y(t)), (x, y(t)), color="ink", width=0.8)
        c.text((x - 0.2, y(t)), f"{t} °C", pos="left", gap=0)
    for t, words, colour in STEPS:
        c.segment((x, y(t)), (x + 0.75, y(t)), color=colour, width=1.6 if colour == HOT else 1.0, layer=MARK)
        c.text((x + 0.9, y(t)), f"{t}", pos="right", gap=0, color=colour)
        c.text((x + 1.7, y(t)), words, pos="right", gap=0)
    c.segment((6.6, y(20)), (6.6, y(165)), color="mutedtext", width=1.0)
    for t in (20, 165):
        c.segment((6.45, y(t)), (6.6, y(t)), color="mutedtext", width=1.0)
    c.text((6.8, y(108)), "with food in it", pos="right", gap=0)
    c.text((6.8, y(76)), "the pan stays low", pos="right", gap=0)
    c.arrow((10.9, y(20)), (10.9, y(225)), color=HOT, width=1.3)
    c.text((11.05, y(140)), "empty,", pos="right", gap=0)
    c.text((11.05, y(108)), "it climbs", pos="right", gap=0)
