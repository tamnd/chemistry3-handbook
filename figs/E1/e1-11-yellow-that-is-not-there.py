"""E1, Chapter 11, fig:led-yellow-that-is-not-there. One yellow light, or red and green together: the same answer of the three cones."""

from _e1 import page
from _e1_11 import LIGHT, box, photon, words

from chb.figlib import FULL, figure, tint

ANSWER = (("long", 0.95, "red"), ("middle", 0.75, "green"), ("short", 0.03, "blue"))


@figure("e1-11-yellow-that-is-not-there", size=(FULL, 2.7), kind="drawing",
        alt="Two rows. Above: one yellow wave goes into an eye. Below: a red wave and a green wave go into an eye. In both rows the bars for the three kinds of cones "
            "are the same, long high, middle nearly as high, short almost nothing, and the result is the word yellow.")
def yellow(c):
    page(c, FULL, 2.7)
    for y, lights in ((5.0, ("yellow",)), (1.9, ("red", "green"))):
        for k, name in enumerate(lights):
            dy = 0.0 if len(lights) == 1 else 0.38 - 0.76 * k
            words(c, 1.35, y + dy, name, pos="left")
            photon(c, (1.5, y + dy), (4.3, y + 0.3 * dy), LIGHT[name], waves=6 if name != "red" else 5)
        c.circle((5.2, y), 0.8, color="ink", width=1.1, fill="white")
        c.path([(4.52, y + 0.42), (4.36, y + 0.2), (4.32, y), (4.36, y - 0.2), (4.52, y - 0.42)], color="ink", width=1.0, fill="#E0F2FE")
        c.circle((4.72, y), 0.2, fill="#27272A", color=None)
        c.arrow((6.15, y), (6.9, y), width=1.2)
        for k, (name, h, colour) in enumerate(ANSWER):
            x = 7.3 + 1.15 * k
            box(c, x, y - 0.75, x + 0.7, y - 0.75 + 1.6 * h, fill=tint(LIGHT[colour], 0.45), color=LIGHT[colour])
            words(c, x + 0.35, y - 1.05, name, size="footnotesize")
        c.segment((7.1, y - 0.75), (10.5, y - 0.75), width=0.8)
        c.arrow((10.7, y), (11.4, y), width=1.2)
        words(c, 11.5, y, ["``yellow''"], pos="right")
    words(c, 8.8, 6.45, "the three kinds of cones")
