"""E1, Chapter 10, fig:glu-hold-to-the-wall. Three ways in which a glued joint breaks."""

from _e1_10 import GLUE, GLUE_EDGE, GROUND, GROUND_EDGE, area, page, words

from chb.figlib import FULL, figure

TOOTH = (0, 0.25, -0.05, 0.3, 0.05, 0.28, -0.02, 0.22, 0.0)


def tear(x0, x1, y, high=1.0):
    """The line of a tear from x0 to x1 round the height y."""
    return [(x0 + (x1 - x0) * k / (len(TOOTH) - 1), y + high * (t - 0.12)) for k, t in enumerate(TOOTH)]


def block(c, x0, y0, x1, y1):
    area(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], GROUND, GROUND_EDGE, 1.0)


@figure("e1-10-hold-to-the-wall-hold-to-itself", size=(FULL, 2.45), kind="drawing",
        alt="Three pairs of grey blocks that have come apart, with yellow glue. Left: the upper block is bare, and the whole smooth layer is on the lower one. Middle: the layer is torn, and both "
            "blocks have a part of it with a rough edge. Right: the layer is whole and still holds the lower block and a piece of the upper one, and the upper block is broken above it.")
def breaks(c):
    page(c, FULL, 2.45)
    w = 3.5
    for k, lines in enumerate((["the glue came off", "one side: adhesion"], ["the glue is torn", "in itself: cohesion"], ["the thing broke,", "and the joint holds"])):
        x0 = 0.3 + 4.7 * k
        x1, mid = x0 + w, x0 + w / 2
        block(c, x0, 1.45, x1, 2.55)
        if k == 0:
            area(c, [(x0, 2.55), (x1, 2.55), (x1, 3.0), (x0, 3.0)], GLUE, GLUE_EDGE)
            block(c, x0, 3.75, x1, 4.85)
        elif k == 1:
            low = tear(x0, x1, 2.9)
            area(c, [(x0, 2.55), *low, (x1, 2.55)], GLUE, GLUE_EDGE)
            up = [(a, b + 0.75) for a, b in low]
            area(c, [(x0, 3.95), *up, (x1, 3.95)], GLUE, GLUE_EDGE)
            block(c, x0, 3.95, x1, 5.05)
        else:
            area(c, [(x0, 2.55), (x1, 2.55), (x1, 3.0), (x0, 3.0)], GLUE, GLUE_EDGE)
            low = tear(x0, x1, 3.4, 1.4)
            area(c, [(x0, 3.0), *low, (x1, 3.0)], GROUND, GROUND_EDGE, 1.0)
            up = [(a, b + 0.75) for a, b in low]
            area(c, [(x0, 5.05), *up, (x1, 5.05)], GROUND, GROUND_EDGE, 1.0)
        c.arrow((mid, 5.15), (mid, 5.85), color="ink", width=1.4)
        words(c, mid, 0.65, lines)
