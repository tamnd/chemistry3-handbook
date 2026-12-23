"""E1, Chapter 9, fig:scl-problem-flat. Problem: a flat with five stains."""

from _e1 import WATER, page
from _e1_09 import IRON, RUST, STONE, kettle, quad
from _e1_09b import FATC, frame

from chb.figlib import FILL, FULL, MAIN, figure, tint

TITLES = ("steel kettle", "steel pan", "old tub", "white shirt", "door handle")


@figure("e1-09-problem-five-stains", size=(FULL, 1.75), kind="drawing",
        alt="Five frames. One: a kettle with a pale rough layer on its floor. Two: a pan in which water stands in round drops on a brown film of fat. Three: "
            "a tub with a brown streak below the tap. Four: a white shirt with a flat red spot. Five: a door handle on which nothing is seen.")
def flat(c):
    page(c, FULL, 1.75)
    w, g = 2.55, 0.16
    for k, title in enumerate(TITLES):
        frame(c, 0.05 + k * (w + g), 0.1, w, 3.6, title, k + 1)
    kettle(c, 0.62, 0.8, 0.52, layer=0.28)
    x = 2.76
    c.path([(x + 0.25, 1.9), (x + 0.4, 0.95), (x + 1.75, 0.95), (x + 1.9, 1.9)], color=IRON, width=2.2)
    c.segment((x + 1.88, 1.75), (x + 2.45, 2.05), color=IRON, width=4)
    c.segment((x + 0.44, 1.03), (x + 1.71, 1.03), color=FATC, width=3, layer=MAIN)
    for a in (0.65, 1.05, 1.45):
        c.circle((x + a, 1.2), 0.12, color=WATER, width=0.8, fill=tint(WATER, 0.7), layer=MAIN)
    x += w + g
    c.path([(x + 0.25, 3.3), (x + 1.2, 3.3), (x + 1.2, 2.9)], color=IRON, width=5)
    c.path([(x + 0.5, 2.5), (x + 0.5, 0.7), (x + 2.35, 0.7), (x + 2.35, 2.5)], color=IRON, width=1.6)
    c.path([(x + 1.1, 2.45), (x + 1.3, 2.45), (x + 1.45, 0.75), (x + 0.95, 0.75)], closed=True, color=None, fill=tint(RUST, 0.25), layer=MAIN)
    x += w + g
    c.path([(x + 0.75, 0.6), (x + 0.75, 2.3), (x + 0.35, 1.85), (x + 0.1, 2.2), (x + 0.85, 3.15), (x + 1.7, 3.15), (x + 2.45, 2.2), (x + 2.2, 1.85), (x + 1.8, 2.3), (x + 1.8, 0.6)],
           closed=True, color=IRON, width=1.4, fill="white", layer=FILL)
    c.path([(x + 1.0, 1.6), (x + 1.2, 1.9), (x + 1.5, 1.8), (x + 1.55, 1.45), (x + 1.25, 1.3)], closed=True, color=None, fill="#9F1239", layer=MAIN)
    x += w + g
    quad(c, x + 0.5, 0.35, x + 2.1, 3.4, color=IRON, width=1.4, fill=tint("#B45309", 0.88), layer=FILL)
    c.circle((x + 1.75, 1.8), 0.13, color=IRON, width=1.2, fill=tint(IRON, 0.5), layer=MAIN)
    c.segment((x + 1.75, 1.8), (x + 1.05, 1.8), color=IRON, width=5, layer=MAIN)
