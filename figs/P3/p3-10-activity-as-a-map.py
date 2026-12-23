"""P3, Chapter 10, fig:mix-activity-as-a-map. From what you weigh to the chemical potential."""

from _p3 import GIBBS, GREY, page
from _p3_10 import FIRST, SECOND
from _p3_ideas import box, link

from chb.figlib import FULL, figure

H = 2.3


@figure("p3-10-activity-as-a-map", size=(FULL, H), kind="map",
        alt="Five boxes joined by arrows. What you weigh gives the mole fraction. Then comes the choice of a line, Raoult or Henry, in a strong box. Then the activity, "
            "from a measured pressure or a table. The logarithm gives the chemical potential.")
def way(c):
    page(c, FULL, H)
    y = 3.35
    a = box(c, 1.45, y, 2.3, 1.5, ("weigh", "A and B"))
    b = box(c, 4.2, y, 1.5, 1.5, ("$x$",), SECOND)
    d = box(c, 6.9, y, 2.2, 1.5, ("choose", "a line"), FIRST, strong=True)
    e = box(c, 9.6, y, 1.5, 1.5, ("$a$",), SECOND)
    f = box(c, 12.3, y, 1.5, 1.5, (r"$\mu$",), GIBBS)
    for p, q in ((a, b), (b, d), (d, e), (e, f)):
        link(c, p, q)
    c.text((2.95, 4.5), "divide", color="mutedtext")
    c.text((8.25, 4.5), "measure $p$", color="mutedtext")
    c.text((11.0, 4.5), r"$RT\ln a$", color="mutedtext")
    for x, words in ((4.2, "how much?"), (6.9, "from where?"), (9.6, "how strongly?"), (12.3, "how high?")):
        c.text((x, 2.0), words)
    box(c, 6.9, 0.65, 5.6, 0.8, "Raoult's line or Henry's line", GREY)
    c.arrow((6.9, 1.12), (6.9, 1.7), color="ink", width=0.8)
