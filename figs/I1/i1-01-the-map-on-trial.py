"""I1, Chapter 1, Section 6 and the summary: the paper strips, the finished map with five walls, and the map with everything on it."""

from chb.figlib import FULL, figure

from _i1_01 import DOWN, HALF, HALVES, MARK, METAL, METALS, OTHER, RADIUS, SERIES, SPOT, UP, WRONG, Map, page, rect, say, words

COLOURS = "real"   # the same colours as the map of Section 2


@figure("i1-01-lab-strips", size=(FULL, 2.5), kind="drawing",
        alt="A paper strip three times, with five squares from top to bottom: 84, 121, 122, 142, 145. First with all numbers. Then a flap covers the second "
            "number, and arrows from 84 and 122 lead to the forecast 103. Then the flap lies beside the strip, and the square shows 121: 18 too low, no hit.")
def strips(c):
    page(c, FULL, 2.5)
    numbers = (84, 121, 122, 142, 145)
    for v, s in zip(numbers, ("B", "Al", "Ga", "In", "Tl"), strict=True):
        say(RADIUS[s], v)
    w, h, top = 1.25, 0.98, 5.75
    for n, x in enumerate((1.0, 4.4, 9.4)):
        for i, v in enumerate(numbers):
            y = top - h * i
            rect(c, x, y - h, x + w, y, fill="#FFFDF5", width=0.9)
            if not (n == 1 and i == 1):
                words(c, x + w / 2, y - h / 2, str(v))
        words(c, x + w / 2, 0.35, ("write", "cover", "look")[n])
        words(c, x + w / 2, 6.05, "A")
    x = 4.4
    rect(c, x + 0.04, top - 2 * h + 0.04, x + w - 0.04, top - h - 0.04, fill="#F0CF7A", width=1.1)
    for y in (top - h / 2, top - 2.5 * h):
        c.path([(x + w + 0.1, y), (x + w + 0.75, y), (x + w + 0.75, top - 1.5 * h + (0.25 if y > top - 1.5 * h else -0.25))], color=MARK, width=1.4)
    words(c, x + w + 0.3, top - 1.5 * h, f"mean {(84 + 122) // 2}", pos="right", color=MARK)
    x = 9.4
    c.polygon([(x - 0.2, top - 2 * h - 0.1), (x - 0.12, top - h - 0.14), (x - 1.29, top - h + 0.02), (x - 1.37, top - 2 * h + 0.06)], fill="#F0CF7A", width=1.1)
    words(c, x + w + 0.2, top - 1.5 * h, "18 too low", pos="right", color=WRONG)
    words(c, x + w + 0.2, top - 2.05 * h, "no hit", pos="right", color=WRONG)


WALLS = (("H", "H", 1), ("B", "F", 2), ("Ga", "Br", 4), ("Tl", "At", 6), ("Fr", "Og", 7))


def walls(c, m, width=3.4):
    """The five walls: a line over the squares where each begins, with its number at the right end."""
    for n, (a, b, _) in enumerate(WALLS):
        x0, _, _, y = m.edges(a)
        x1 = m.edges(b)[2]
        c.segment((x0, y), (x1, y), color=WRONG, width=width)
        c.circle((x1, y), 0.23, fill=WRONG, color=WRONG, width=0.5)
        c.label((x1, y), str(n + 1), pos="center", gap=0, color="white")


@figure("i1-01-lab-map-with-walls", size=(FULL, 2.9), kind="periodic-table",
        alt="A hand made map of the main groups with five thick red lines: around hydrogen, over boron to fluorine, over gallium to bromine, over thallium to astatine, and over the "
            "whole bottom row. Beside it the reasons: no family, small and little room, ten d electrons, fourteen f electrons, only computed.")
def lab_map(c):
    page(c, FULL, 2.9)
    m = Map(c, 0.15, 6.85, 0.92, 0.93, gap=0.35, last=7)
    m.all()
    walls(c, m)
    for n, text in enumerate(("no family", "small, little room", "ten d electrons", "fourteen f electrons", "only computed")):
        y = 5.9 - 1.15 * n
        c.circle((8.75, y), 0.24, fill=WRONG, color=WRONG, width=0.5)
        c.label((8.75, y), str(n + 1), pos="center", gap=0, color="white")
        words(c, 9.15, y, text, pos="right")


@figure("i1-01-summary-map", size=(FULL, 3.3), kind="periodic-table",
        alt="The map of the main groups in three colours for metals, half-metals and non-metals, with the stair as a thick line. Three arrows show the diagonal pairs Li and Mg, Be and Al, "
            "B and Si. Red lines with the numbers 1 to 5 are the walls. Outside the map an arrow to the right says smaller, dearer, and an arrow down says larger, cheaper.")
def summary(c):
    page(c, FULL, 3.3)
    m = Map(c, 1.45, 7.35, 1.18, 0.9, gap=0.4, last=7)
    fills = {s: METAL if s in METALS else HALF if s in HALVES else OTHER for s in SPOT}
    for s in ("At", *"Nh Fl Mc Lv Ts Og".split()):
        fills[s] = "white"
    m.all(fills)
    m.stair()
    for a, b in (("Li", "Mg"), ("Be", "Al"), ("B", "Si")):
        p, q = m.at(a), m.at(b)
        dx, dy = q[0] - p[0], q[1] - p[1]
        c.arrow((p[0] + 0.27 * dx, p[1] + 0.27 * dy), (p[0] + 0.73 * dx, p[1] + 0.73 * dy), color=SERIES[3], width=2.4)
    walls(c, m)
    c.arrow((2.9, 7.75), (9.9, 7.75), color=DOWN, width=2.4)
    words(c, 6.4, 8.08, "atom smaller, electron dearer")
    c.arrow((1.0, 6.9), (1.0, 1.3), color=UP, width=2.4)
    c.raw(r"\node[rotate=90, font=\small] at (0.55, 4.1) {atom larger, electron cheaper};")
    for x, fill, name in ((1.5, METAL, "metal"), (4.6, HALF, "half-metal"), (8.3, OTHER, "non-metal")):
        rect(c, x, 0.2, x + 0.55, 0.62, fill=fill, color="muted", width=0.6)
        words(c, x + 0.7, 0.41, name, pos="right")
