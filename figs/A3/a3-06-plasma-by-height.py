"""A3, Chapter 6, fig:flm-height. The temperature of the plasma against the height, with two places from a source."""

from _a3 import page, tint
from _a3_06 import words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

H = 2.7
FOOT, LOOK, WHERE = 10000, (6000, 8000), (15, 20)        # K, K and mm over the coil: harveyac21emission
INK = "#86198F"


@figure("a3-06-plasma-by-height", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Temperature against the height over the coil. A point at the foot stands at 10,000 kelvin. A box from 15 to 20 millimetres and from 6,000 to 8,000 kelvin shows where the instrument looks. A dashed curve that falls from the point through the box is a sketch.")
def height(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 30), (0, 12000), box=(1.7, 1.1, 10.2, 5.9))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 2000, 4000, 6000, 8000, 10000, 12000), yticklabels=("0", "2{,}000", "4{,}000", "6{,}000", "8{,}000", "10{,}000", "12{,}000"), grid=True)
    (x0, y0), (x1, y1) = f(WHERE[0], LOOK[0]), f(WHERE[1], LOOK[1])
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(INK, 0.6), color=INK, width=1.3)
    f.curve(lambda h: 10000 - 9.8 * h * h if h < 17.5 else 10000 - 9.8 * 17.5 ** 2 - 343 * (h - 17.5), 0, 28, color=INK, width=1.4, dash="dashed")
    c.circle(f(0, FOOT), 0.13, n=24, fill=INK, color=INK)
    words(c, f(0.8, 0)[0], f(0, 10900)[1], "the foot", pos="right", color=INK)
    words(c, x1 + 0.2, y1 + 0.62, "the instrument", pos="right", color=INK)
    words(c, x1 + 0.2, y1 + 0.2, "looks here", pos="right", color=INK)
    words(c, f(3, 0)[0], f(0, 7550)[1], "the curve is", "a sketch", pos="right", color="mutedtext")
    words(c, 5.95, 0.3, "height over the coil, mm", color="mutedtext")
    words(c, 0.2, 6.5, "temperature, K", pos="right", color="mutedtext")
