"""B3, Chapter 4, fig:rpl-slide. The shares of heavy, middle and light DNA against the number of generations, from _b3_04. The moving figure is interactive/slide-the-doublings."""

from _b3 import EDGE, page
from _b3_01 import plot, words
from _b3_04 import half, heavy, level, light, tube
from chb.figlib import FULL, figure

HEAVY, MIDDLE, LIGHT = "#1E3A8A", "#0F6868", "#B45309"
NOW = 1.5


@figure("b3-04-slide-the-doublings", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three curves against 0 to 5 generations. Heavy falls from 100 percent to nothing at one generation. The middle kind climbs to 100 percent at one generation and then falls to a half with each further one. Light begins at one and climbs. Beside the graph a tube shows the two bands at 1.5 generations.")
def slide(c):
    page(c, FULL, 2.9)
    at = plot(c, 1.2, 1.3, 8.6, 5.2, (0, 5), (0, 100), range(6), range(0, 101, 25), "generations", "percent of the DNA")
    for f, ink in ((heavy, HEAVY), (half, MIDDLE), (light, LIGHT)):
        last = 1 if f is heavy else 5
        first = 1 if f is light else 0
        c.path([at(first + (last - first) * k / 60, 100 * f(first + (last - first) * k / 60)) for k in range(61)], color=ink, width=2.4)
    words(c, *at(0.2, 90), "heavy", colour=HEAVY, pos="right")
    words(c, *at(1.62, 88), "half and half", colour=MIDDLE, pos="right")
    words(c, *at(3.05, 91), "light", colour=LIGHT, pos="right")
    c.segment(at(NOW, 0), at(NOW, 100), color=EDGE, width=0.9, dash="dashed")
    for f, ink in ((half, MIDDLE), (light, LIGHT)):
        c.circle(at(NOW, 100 * f(NOW)), 0.1, fill=ink, color="white", width=0.8)
    y, h = 1.0, 5.6
    tube(c, 11.0, y, 1.1, h, {0: light(NOW), 0.5: half(NOW)}, 0.34)
    for where, name in ((0, "light"), (0.5, "half"), (1, "heavy")):
        words(c, 11.7, level(y, h, where), name, "right")
    words(c, 11.4, 0.5, "1.5 generations")
