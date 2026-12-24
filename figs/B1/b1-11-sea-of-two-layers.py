"""B1, Chapter 11, fig:lip-sea. One marked lipid at five moments. The path is invented."""

from _b1 import page
from _b1_11 import EDGE, GREY, SEA, TAIL, say, sheet, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.05
PATH = (1, 2, 4, 3, 5)


@figure("b1-11-sea-of-two-layers", size=(FULL, H), kind="drawing",
        alt="Five pictures of a piece of a sheet from the side, one after the other. One lipid of the upper layer is red. It stands at place 2, then 3, 5, 4 and 6 of the upper layer, and it is never in the lower layer. Below, an arrow for the time.")
def f(c):
    page(c, FULL, H)
    for k, place in enumerate(PATH):
        x = 0.1 + 2.67 * k
        c.polygon([(x, 1.1), (x + 2.55, 1.1), (x + 2.55, 5.0), (x, 5.0)], color=None, fill=SEA, layer=FILL)
        c.polygon([(x, 1.85), (x + 2.55, 1.85), (x + 2.55, 4.25), (x, 4.25)], color=None, fill=tint(TAIL, 0.88))
        sheet(c, x + 0.22, x + 2.33, 3.05, half=1.2, step=0.42, r=0.17, seed=k + 3, soft=0.05, jitter=0.05, marks={("up", place): EDGE})
    c.path([(0.2, 0.62), (11.7, 0.62)], color="ink", width=0.9, arrow="->")
    say(c, 11.85, 0.62, "time", GREY, "right")
