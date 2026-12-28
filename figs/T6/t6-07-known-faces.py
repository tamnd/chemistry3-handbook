"""T6, Chapter 7, section 4. The gallery: four vessels, their E(t), and how much has left at one half and at one space time."""

from _t6 import GREY, REAL, TANK, TUBE, curve, page, panel, plot, rect, says, tint, under, words
from _t6_07 import FULL, figure, layer_e, layer_f, same, tanks_e, tanks_f

H = 3.6


def pot(c, x, y, colour, s=0.62):
    c.path([(x - s / 2, y + 0.42), (x - s / 2, y - 0.3), (x + s / 2, y - 0.3), (x + s / 2, y + 0.42)], color=colour, width=1.6)
    rect(c, x - s / 2, y - 0.3, x + s / 2, y + 0.22, colour=None, width=0, fill=tint(colour, 0.7))
    c.segment((x, y - 0.12), (x, y + 0.6), width=1.0)
    c.segment((x - 0.14, y - 0.12), (x + 0.14, y - 0.12), width=1.6)


@figure("t6-07-known-faces", size=(FULL, H), kind="graph",
        alt="Four rows, each with a vessel, its curve and two numbers. One stirred tank: the curve falls from the start, 39 of 100 have left at one half of the space time and 63 at one. Three tanks in a row: a hill, 19 and 58. A tube: a needle, 0, and all at one. A flow in layers: a sharp edge at one half and a tail, 0 and 75.")
def way(c):
    page(c, FULL, H)
    words(c, 5.95, 8.75, "its curve")
    words(c, 10.05, 8.75, "out at half")
    words(c, 12.25, 8.75, "out at one")
    rows = (("a stirred tank", TANK, lambda x: tanks_e(1, x), 0, 1.3, (39, 63)), ("tanks in a row", REAL, lambda x: tanks_e(3, x), 0, 1.0, (19, 58)),
            ("a tube", TUBE, None, 0, 1.0, (0, 100)), ("a flow in layers", GREY, layer_e, 0.5, 4.4, (0, 75)))
    same(100 * tanks_f(1, 0.5), 39, 0), same(100 * tanks_f(1, 1), 63, 0), same(100 * tanks_f(3, 0.5), 19, 0), same(100 * tanks_f(3, 1), 58, 0), same(layer_f(1), 0.75, 9)
    for k, (name, colour, f, a, top, (h, o)) in enumerate(rows):
        y = 6.5 - 1.95 * k
        panel(c, 0.1, y, 13.35, y + 1.85)
        words(c, 1.75, y + 0.35, name)
        if k == 0:
            pot(c, 1.75, y + 1.0, colour)
        elif k == 1:
            for i in range(3):
                pot(c, 0.95 + 0.8 * i, y + 1.0, colour, 0.5)
                if i < 2:
                    c.segment((1.2 + 0.8 * i, y + 1.1), (1.5 + 0.8 * i, y + 1.1), color=colour, width=1.4)
        else:
            for s in (-1, 1):
                c.segment((0.6, y + 1.15 + 0.27 * s), (2.9, y + 1.15 + 0.27 * s), color=colour, width=1.8)
            if k == 3:
                c.path([(1.0 + 1.6 * (1 - (i / 8) ** 2), y + 1.15 + 0.25 * i / 8) for i in range(-8, 9)], width=1.2)
            else:
                c.segment((1.8, y + 0.9), (1.8, y + 1.4), width=1.2)
        at = plot(c, (3.9, y + 0.3, 8.1, y + 1.45), (0, 3), (0, top), (), ())
        c.segment(at(1, 0), at(1, top), width=0.8, dash="dotted")
        if f:
            under(c, at, f, a, 2.95, colour)
            if a:
                c.segment(at(a, 0), at(a, f(a)), color=colour, width=1.8)
            curve(c, at, f, a, 2.95, colour=colour, width=1.8)
        else:
            c.segment(at(1, 0), at(1, top), color=colour, width=3)
        words(c, 10.05, y + 0.92, rf"{h} \%")
        words(c, 12.25, y + 0.92, rf"{o} \%" if o < 100 else "all, at once")
    says(c, 13.3, 0.28, "computed, the dotted line is one space time")
