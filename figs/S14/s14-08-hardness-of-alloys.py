"""S14, Chapter 8, fig:met-hardness-of-alloys. The Brinell hardness of copper with tin, read from a curve of nbs1943."""

from _s14_08 import COPPER, EDGE, FILL, MARK, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

READ = ((0, 34), (2.5, 61), (5, 87), (7.5, 97), (10, 100), (15, 120), (20, 182))     # percent of tin by mass, Brinell number


@figure("s14-08-hardness-of-alloys", size=(FULL, 2.7), kind="graph",
        alt="A graph of the Brinell hardness against the percent of tin in copper. The points are 34 without tin, 61 at 2.5 percent, 87 at 5, 97 at 7.5, 100 at 10, 120 at 15 and 182 at 20. "
            "From about 18 percent on the ground is grey, because such bronze does not stretch.")
def hardness_of_alloys(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 22), (0, 220), box=(1.35, 1.35, 12.9, 6.0))
    (x0, y0), (x1, y1) = f(18, 0), f(22, 220)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(MARK, 0.86), color=None, layer=FILL)
    f.axes("", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 50, 100, 150, 200), over=(0.2, 0.25))
    c.path([f(*p) for p in READ], color=EDGE[COPPER], width=1.4)
    for x, y in READ:
        c.point(f(x, y), color=EDGE[COPPER], r=2.6)
        if x in (0, 5, 10, 20):
            c.label(f(x, y), str(y), pos="above" if x else "below right", gap=5)
    c.text((1.45, 6.45), STRUT + "Brinell hardness", pos="right", gap=0)
    c.text((7.1, 0.42), STRUT + "percent of tin, by mass")
    c.text(((x0 + x1) / 2, 2.5), STRUT + "does not")
    c.text(((x0 + x1) / 2, 2.0), STRUT + "stretch")
