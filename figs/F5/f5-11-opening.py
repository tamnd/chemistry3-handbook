"""F5, Chapter 11, the opening and the first figure: a line of letters, its rings, caffeine three times, ethanol three times."""

from _f5_11 import CAFFEINE, CHOLESTEROL, CHOSEN, FINE, RAW, STRUT, Graph, card, layout, lines, net, page, pairs, put, tags, tint, tt

from chb.figlib import FULL, figure, models, molecules, style, table
from chb.figlib import chem as ch

ROUND = molecules.structure("structures/cholesterol.yaml")
WAKE = molecules.structure("structures/caffeine.yaml")
WINE = molecules.structure("structures/ethanol.yaml")


@figure("f5-11-opening-line-and-rings", size=(FULL, 2.75), kind="drawing",
        alt="Above, cholesterol as one line of 47 letters, digits and signs. Below, the same molecule as a line drawing: four rings that lie side by side, three with six corners and one with "
            "five, an OH group on the left and a chain with branches on the right.")
def opening(c):
    page(c, FULL, 2.75)
    assert len(CHOLESTEROL) == 47
    card(c, 0.1, 5.75, 13.36, 6.7, fill="#FFFDF5")
    pitch = 13.0 / 47
    for k, ch_ in enumerate(CHOLESTEROL):
        c.text((0.23 + (k + 0.5) * pitch, 6.22), tt(ch_))
    d = molecules.skeletal(c, ROUND, (3.0, 3.0), bond=0.95)
    x0, y0, x1, y1 = d.box
    print("box", d.box)


@figure("f5-11-three-views-caffeine", size=(FULL, 2.95), panels=3, kind="three-views",
        alt="Three views of caffeine. What you see: a closed jar with white powder and a label. What the particles do: a model of one molecule with 24 atoms, two rings side by side. What the "
            "symbols say: the list of 14 atoms besides hydrogen and the list of 15 bonds as pairs of numbers, with the formula below.")
def three_views(see, do, symbols):
    w, h = 4.36, 5.9
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, w, 0, h)
        c.path([(0, 0), (w, 0), (w, h), (0, h)], color="light", width=style.AXIS, closed=True, layer=0)
        c.fixed = 0
    see.rounded_rect(0.95, 1.3, 3.41, 4.6, 0.3, color="ink", width=1.1, fill="#F8FAFC")
    see.polygon([(1.03, 1.55), (1.25, 1.38), (3.11, 1.38), (3.33, 1.55), (3.33, 3.6), (2.7, 3.75), (2.1, 3.62), (1.5, 3.78), (1.03, 3.65)], fill="#E9ECEF", color="muted", width=0.7)
    see.rounded_rect(0.85, 4.6, 3.51, 5.1, 0.1, color="ink", width=1.0, fill="#94A3B8")
    see.rounded_rect(1.3, 1.95, 3.06, 2.85, 0.08, color="muted", width=0.7, fill="white")
    see.text((2.18, 2.4), STRUT + "caffeine")
    see.text((2.18, 0.6), STRUT + "a white powder")
    models.molecule(do, WAKE, 0, 0, scale=0.5, at=(2.18, 3.1))
    do.text((2.18, 0.6), STRUT + "one molecule")
    g = Graph(CAFFEINE)
    symbols.text((0.75, 5.4), STRUT + "atoms")
    symbols.text((2.95, 5.4), STRUT + "bonds")
    for k, s in enumerate(g.atoms):
        symbols.text((0.4 + 0.75 * (k // 7), 4.85 - 0.5 * (k % 7)), tt(f"{k + 1:2d} {s}"), size=FINE)
    for k, (a, b) in enumerate(pairs(g)):
        symbols.text((2.05 + 0.92 * (k // 5), 4.85 - 0.5 * (k % 5)), tt(f"{a},{b}"), size=FINE)
    assert g.formula() == "C8H10N4O2"
    symbols.label((2.18, 0.6), r"\mathrm{C_8H_{10}N_4O_2}", pos="center")


@figure("f5-11-drawing-graph-table", size=(FULL, 1.95), kind="drawing",
        alt="Ethanol three times. Left, the line drawing: a corner, an end and the letters OH. In the middle three discs with C, C and O in a chain, with the numbers 1, 2 and 3 beside them. "
            "Right, a table: atom 1 C has the neighbour 2, atom 2 C has 1 and 3, atom 3 O has 2.")
def three_times(c):
    page(c, FULL, 1.95)
    g = Graph("CCO")
    for x, words in ((2.0, "a line drawing"), (6.5, "points and lines"), (11.2, "a table")):
        c.text((x, 4.55), STRUT + words, color=RAW)
    molecules.skeletal(c, WINE, (1.0, 2.0), bond=1.25)
    at = put(layout(g, WINE), (6.5, 2.2), 1.15)
    net(c, g, at, r=0.32, numbers=tags(g, at))
    table.Table(c, [["1 C", "2"], ["2 C", "1, 3"], ["3 O", "2"]], head=["atom", "neighbours"], widths=[1.5, 2.4], height=0.72, at=(9.25, 3.95))
    for x in (4.05, 8.6):
        c.arrow((x - 0.3, 2.3), (x + 0.3, 2.3), color="muted", width=1.6)
    assert [g.near(k) for k in (1, 2, 3)] == [[2], [1, 3], [2]]


__all__ = ["CHOSEN", "lines", "tint"]
