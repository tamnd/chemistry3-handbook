"""F6, Chapter 5, fig:tpo-sketch. From the sketch to the copper and to the print: the copper is a mirror of the two others."""

from _f6_05 import CREAM, FULL, GREY, INK, SOURCE, WOOD, box, figure, math, page, say, smooth


def thing(c, x, side, colour):
    """A bulb, a neck and a bell with two letters and a name in the corner. side is 1, or -1 for the mirror. The letters are strokes, so that they turn as well."""
    p = lambda u, v: (x + side * u, v)
    def line(*points, width=1.1):
        c.path([p(*q) for q in points], color=colour, width=width)
    ring = lambda u, v, r: line(*[(u + r * math.cos(math.pi * k / 20), v + r * math.sin(math.pi * k / 20)) for k in range(41)])
    ring(-1.0, 3.2, 0.52)
    for d in (-0.07, 0.07):
        line(*smooth([(-0.95 + d, 3.72), (-0.82 + d, 4.3), (-0.3, 4.55 + d), (0.15 + d, 3.9), (0.35 + d, 2.75), (0.72, 2.42 + d), (0.95 + d, 2.8), (0.95 + d, 3.25)]))
    line((0.45, 2.55), *[(0.95 - 0.5 * math.cos(math.pi * k / 16), 3.75 + 0.5 * math.sin(math.pi * k / 16)) for k in range(17)], (1.45, 2.55))
    line((0.05, 2.95), (0.05, 2.1), (1.65, 2.1), (1.65, 2.95))
    line((-1.6, 2.6), (-1.6, 1.75), (-0.4, 1.75), (-0.4, 2.6))
    line((-1.15, 3.05), (-1.0, 3.42), (-0.85, 3.05), width=0.9)                       # A
    line((-1.09, 3.18), (-0.91, 3.18), width=0.9)
    line((0.98, 3.75), (0.8, 3.75), (0.8, 3.42), (0.98, 3.42), width=0.9)             # E
    line((0.8, 3.59), (0.94, 3.59), width=0.9)
    line(*[(0.55 + 0.05 * k, 1.35 + 0.09 * math.sin(1.9 * k)) for k in range(24)], width=0.8)        # the name in the corner


@figure("f6-05-sketch-to-plate", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three panels with arrows between them. A sketch on paper: a bulb with a neck that leads to the right under a bell, "
            "with the letters A and E. The same in a sheet of copper, but the wrong way round: the bulb is at the right and the "
            "letters are in mirror writing. The print on paper is the right way round again.")
def sketch_to_plate(c):
    page(c, FULL, 2.3)
    looks = (("the sketch", 1, GREY, "white", GREY), ("the lines in the copper", -1, "#5A2E12", "#E3B08C", "#9A5B33"), ("the print", 1, INK, CREAM, WOOD))
    for k, (words, side, line, ground, edge) in enumerate(looks):
        x = 2.05 + 4.68 * k
        box(c, x - 1.95, 1.0, x + 1.95, 5.6, ground, edge, 1.4)
        thing(c, x, side, line)
        say(c, x, 0.5, words, size="normalsize")
        if k < 2:
            c.arrow((x + 2.05, 3.3), (x + 2.62, 3.3), color=SOURCE, width=1.8)
