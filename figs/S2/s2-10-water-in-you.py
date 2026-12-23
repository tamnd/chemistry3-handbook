"""S2, Chapter 10, fig:wtr-water-in-you. Mai beside a picture of her outline, which is blue up to more than half."""

from _s2 import INK, WATER, Art, box, ground, oval, page, person, spline, tube

from chb.figlib import FULL, figure

COLOURS = "real"


def body():
    """The parts of the outline of Mai, in the units of person()."""
    out = [oval((0, 5.15), 1.05, 0.98), spline([(-1.12, 4.35), (-1.25, 5.2), (-0.85, 6.15), (0, 6.42), (0.85, 6.15), (1.25, 5.2), (1.12, 4.35), (0, 4.25)]), tube([(0, 4.4), (0, 3.9)], 0.5),
           spline([(-0.78, 1.65), (-0.86, 2.6), (-0.85, 3.6), (-0.5, 4.08), (0, 3.98), (0.5, 4.08), (0.85, 3.6), (0.86, 2.6), (0.78, 1.65), (0, 1.58)])]
    for x in (-1, 1):
        out += [tube([(0.42 * x, 1.9), (0.46 * x, 0.35)], 0.66, 0.56), spline([(0.46 * x - 0.36, 0.0), (0.46 * x - 0.34, 0.3), (0.46 * x, 0.42), (0.46 * x + 0.34, 0.3), (0.46 * x + 0.36, 0.0)]),
                tube([(0.72 * x, 3.62), (1.25 * x, 2.85), (1.2 * x, 1.95)], 0.52, 0.42)]
    return out


@figure("s2-10-water-in-you", size=(FULL, 3.1), kind="drawing",
        alt="Mai stands beside a large white sheet on the wall. On the sheet is the outline of her body. The outline is blue from the feet up to more than "
            "half.")
def water_in_you(c):
    page(c, FULL, 3.1)
    ground(c, 0.05, 0.05, 13.41, 2.54 * 3.1 - 0.05, floor=1.1)
    person(c, "mai", (3.3, 0.55), 1.02, right=(1.75, 3.0), look=(0.8, 0))
    Art(c).shape(box(6.2, 0.4, 12.8, 7.65, 0.08), "#FFFFFF", "#8C96A3", 1.4)
    a = Art(c, (9.5, 0.75), 1.02)
    for p in body():
        a.shape(p, INK, INK, 4.0)
    for p in body():
        a.shape(p, "#FFFFFF", None)
    top = 3.55
    for p in body():
        if min(y for _, y in p) < top:
            a.shape([(x, min(y, top)) for x, y in p], WATER, None)
    for x in (-0.38, 0.38):
        a.shape(oval((x, 5.16), 0.095, 0.125), INK, None)
    a.stroke([(-0.3, 4.66), (0, 4.52), (0.3, 4.66)], INK, 1.4)
