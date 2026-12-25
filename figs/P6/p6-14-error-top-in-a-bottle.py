"""P6, Chapter 14, fig:top-in-a-bottle. A top is a place on a way, and no substance in a bottle."""

from _p6_14 import cross, ENERGY, FULL, graph, GREY, line, page, rect, SMALL, the_map, WAY, words

from chb.figlib import figure


@figure("p6-14-error-top-in-a-bottle", size=(FULL, 2.9), kind="drawing",
        alt="Left a bottle with the label transition state, crossed out. Right the map of the pass with a red line and three blue "
        "ways that go over it.")
def f(c):
    page(c, FULL, 2.9)
    c.path([(1.6, 1.0), (4.4, 1.0), (4.4, 4.3), (3.6, 5.1), (3.6, 6.2), (2.4, 6.2), (2.4, 5.1), (1.6, 4.3)], closed=True, width=1.6)
    rect(c, 2.25, 6.2, 3.75, 6.6, color=GREY, fill=GREY, k=0.5, width=1.0)
    rect(c, 1.8, 1.9, 4.2, 3.5, color=GREY, fill="white", width=0.9)
    words(c, 3.0, 3.0, "transition", size=SMALL)
    words(c, 3.0, 2.45, "state", size=SMALL)
    cross(c, 0.9, 0.7, 5.1, 6.8)
    g = graph(c, (6.9, 0.95, 12.75, 6.6), (50, 260), (50, 260), [], [], "distance A to B", "distance B to C")
    the_map(c, g)
    line(c, g(50, 50), g(150, 150))
    for j, way in enumerate((((225, 74), (150, 74), (115, 80), (98, 88), (86, 104), (80, 122), (76, 160), (74, 225)),
                             ((240, 92), (165, 84), (128, 88), (104, 96), (94, 110), (90, 135), (92, 180), (88, 240)),
                             ((205, 64), (150, 68), (108, 76), (92, 84), (80, 96), (73, 120), (68, 160), (66, 205)))):
        c.path([g(*q) for q in way], color=WAY, width=1.6, arrow="->", smooth=True)
    words(c, *g(152, 158), "the line at the top", pos="right", size=SMALL, color=ENERGY)
