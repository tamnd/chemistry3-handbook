"""T2, Chapter 9, fig:dst-real-steps. The steps with trays that go 60 percent of the way."""

from _t2 import says
from _t2_09 import FULL, GREY, OUR, WATER, X_B, X_D, dot, frame, page, square, vapour, words

from chb.figlib import figure

PART = 0.6
low, top = OUR.low, OUR.top
line = lambda x: low(x) if x < OUR.xf else top(x)                                                  # noqa: E731


def climb():
    """From the boiler upwards: (x, vapour that comes, vapour that leaves) for each tray, and their number with a decimal part."""
    y, out = vapour(X_B), []
    while y < X_D:
        x = (y - X_B) / OUR.slope + X_B
        if x > OUR.xf:
            x = (y * (OUR.r + 1) - X_D) / OUR.r
        up = y + PART * (vapour(x) - y)
        out.append((x, y, up))
        before, y = y, up
    return out, len(out) - 1 + (X_D - before) / (y - before)


TRAYS, COUNT = climb()
assert round(COUNT, 1) == 18.2 and len(TRAYS) == 19


@figure("t2-09-real-steps", size=(FULL, 3.5), kind="graph",
        alt="The square with the curve, both operating lines and a broken curve that lies 60 percent of the way from the lines to the curve. "
            "Small steps go between the lines and the broken curve. The lowest step is larger and reaches the full curve.")
def views(c):
    page(c, FULL, 3.5)
    g = square(c, 1.4, 1.4, 6.6)
    frame(c, g, OUR, feed=False)
    xs = [X_B + (X_D - X_B) * i / 180 for i in range(181)]
    c.path([g(x, line(x) + PART * (vapour(x) - line(x))) for x in xs], color=WATER, width=1.4, dash="dashed")
    pts = [(X_B, X_B), (X_B, vapour(X_B))]
    for x, y, up in TRAYS:
        pts += [(x, y), (x, min(up, 1))]
    c.path([g(*p) for p in pts], color="ink", width=1.1)
    dot(c, g(X_B, vapour(X_B)), r=0.075)
    c.segment(g(0.06, 0.115), g(0.3, 0.115), color=GREY, width=0.7)
    words(c, *g(0.31, 0.115), "the boiler: a whole stage", pos="right")
    words(c, 8.6, 6.8, "full curve: the liquid", colour="#15803D", pos="right")
    words(c, 8.6, 6.4, "and the vapour agree", colour="#15803D", pos="right")
    words(c, 8.6, 5.4, ["broken curve: 60 percent", "of the way"], colour=WATER, pos="right")
    words(c, 8.6, 4.2, f"{COUNT:.1f} trays", pos="right")
    words(c, 8.6, 3.7, "above the boiler", pos="right")
    says(c, 13.2, 8.1, "computed")
