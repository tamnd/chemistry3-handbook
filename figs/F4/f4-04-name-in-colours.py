"""F4, Chapter 4, fig:cpx-name. The name of the green cobalt salt in pieces, each joined to its place in the drawing."""

from _f4_complex import HUE, brackets, free, octahedron
from _f4_tags import COUNT, MARK, MINUS, page, tag

from chb.figlib import FULL, figure

COLOURS = "real"
NH3, CL, METAL = HUE["NH3"], HUE["Cl"], "#475569"


@figure("f4-04-name-in-colours", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="The name tetraamminedichloridocobalt(III) chloride in seven tags. Tetra and ammine point to four blue ammonia "
            "molecules, di and chlorido to two green chlorines, cobalt to the metal in the middle, the numeral III to its "
            "oxidation number +3, and chloride to the ion outside the bracket.")
def name_in_colours(c):
    page(c, FULL, 3.1)
    x, y = 0.35, 6.75
    ends = []
    for words, w, hue in (("tetra", 1.0, COUNT), ("ammine", 1.45, NH3), ("di", 0.6, COUNT), ("chlorido", 1.6, CL),
                          ("cobalt", 1.3, METAL), ("(III)", 0.95, MARK)):
        ends.append((x, x + w))
        x = tag(c, x, y, words, w, hue)
    ends.append((x + 0.35, x + 1.85))
    tag(c, x + 0.35, y, "chloride", 1.5, MINUS)
    o = (5.2, 2.55)
    octahedron(c, *o, "Co", ["Cl", "Cl"] + ["NH3"] * 4, s=1.45, r=0.42, m=0.38)
    brackets(c, *o, "+", w=2.05, h=2.1, colour=MARK)
    free(c, (10.1, 2.55), "Cl", "-", r=0.42)

    def join(k, l, to, hue, words, at, side):
        u = (ends[k][0] + ends[l][1]) / 2
        c.path([(ends[k][0] + 0.05, y - 0.12), (ends[k][0] + 0.05, y - 0.22), (ends[l][1] - 0.05, y - 0.22),
                (ends[l][1] - 0.05, y - 0.12)], color=hue, width=0.9)
        c.path([(u, y - 0.22), *to], color=hue, width=0.9)
        c.text(at, r"\strut " + words, pos=side, gap=0, color=hue)
    join(0, 1, [(1.6, 3.15), (3.5, 3.15)], NH3, "four", (1.5, 3.45), "left")
    join(2, 3, [(4.2, 5.35), (5.2, 5.35), (5.2, 4.5)], CL, "two", (4.1, 5.3), "left")
    join(4, 4, [(6.6, 5.6), (6.6, 5.6), (5.5, 2.85)], METAL, "", (0, 0), "left")
    join(5, 5, [(7.75, 5.1), (8.0, 5.1)], MARK, r"$x - 2 = +1$, so $x = +3$", (8.1, 5.1), "right")
    join(6, 6, [(ends[6][0] + 0.75, 5.9), (11.7, 5.9), (11.7, 2.55), (10.6, 2.55)], MINUS, "", (0, 0), "left")
