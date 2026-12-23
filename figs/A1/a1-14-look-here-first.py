"""A1, Chapter 14, fig:qua-look-here. A row of points in which no single one is strange, and the eye that follows their order. The numbers are invented."""

from _a1_14 import ANALYTE, TITRANT, page, tint, words

from chb.figlib import FULL, figure

VALUES = (0.4, -1.1, 0.7, -0.3, 1.2, -0.8, 0.1, -1.4, 0.9, -0.5, 0.3, -0.9, 0.2, 0.8, 1.3, 0.5, 1.6, 0.9, 1.1, 0.6, 1.4, 1.0, 1.7, 0.7)
assert all(v > 0 for v in VALUES[12:]) and max(VALUES) < 2


@figure("a1-14-look-here-first", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Twenty-four points in the order of time around a line. The first twelve jump up and down across the line. The last twelve all lie above it, and a band is laid around them. "
            "No single point is far away from the others.")
def look(c):
    page(c, FULL, 1.9)
    x = lambda k: 0.8 + 0.515 * k
    y = lambda v: 2.35 + 0.85 * v
    c.rounded_rect(x(12) - 0.25, y(0) + 0.06, x(23) + 0.25, y(1.7) + 0.25, 0.2, fill=tint(TITRANT, 0.85), color=TITRANT, width=1.1)
    c.segment((0.4, y(0)), (13.1, y(0)), color="ink", width=0.9)
    c.path([(x(k), y(v)) for k, v in enumerate(VALUES)], color="#A9B8D8", width=0.8)
    for k, v in enumerate(VALUES):
        c.circle((x(k), y(v)), 0.09, n=20, fill=ANALYTE, color=None)
    words(c, (3.7, 4.35), "now above, now below", colour="mutedtext")
    words(c, (9.6, 4.35), "twelve in a row above", colour=TITRANT)
    c.arrow((0.5, 0.62), (13.0, 0.62), color="muted", width=0.8)
    words(c, (12.95, 0.28), "time", pos="left", colour="mutedtext")
