"""F4, Chapter 10, fig:rin-look-up. The way from an old name to a drawing, with a second source as a test."""

from chb.figlib import FULL, figure, molecules, tint

from _f4_ring import COUNT, MARK, MINUS, PLUS, molecule, page

ANISOLE = molecules.structure("structures/anisole.yaml")
KEY = "RDOXTESZEPMUJZ"
assert ANISOLE.formula == "C7H8O" and len(KEY) == 14


def box(c, x0, y0, x1, y1, title, colour):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, 0.9), color=colour, width=0.9)
    c.text(((x0 + x1) / 2, y1 - 0.34), rf"\strut \textbf{{{title}}}", color=colour)


def step(c, p, number, words, pos="center"):
    c.text(p, rf"\strut \textbf{{{number}}} {words}", pos=pos, gap=0, color=COUNT)


@figure("f4-10-how-to-look-up", size=(FULL, 2.65), aspect="auto", kind="map",
        alt="A map of four steps. The old name anisole leads to a first record with the name methoxybenzene, the formula C7H8O and a key. "
            "From the name you draw the molecule, a ring with OCH3. You count the drawing and compare it with the formula of the record. "
            "The old name also leads to a second source with a key of its own, and you compare the two keys letter by letter.")
def how_to_look_up(c):
    page(c, FULL, 2.65)
    c.rounded_rect(0.15, 4.55, 2.35, 5.25, 0.12, fill=tint(MINUS, 0.9), color=MINUS, width=0.9)
    c.text((1.25, 4.9), r"\strut anisole", color=MINUS)
    box(c, 4.55, 3.45, 8.75, 6.55, "first record", MARK)
    box(c, 4.55, 0.15, 8.75, 1.65, "second source", PLUS)
    c.text((6.65, 5.5), r"\strut methoxybenzene")
    c.label((6.65, 4.75), r"\mathrm{C_7H_8O}", pos="center")
    c.text((6.65, 4.0), rf"\strut {KEY}")
    c.text((6.65, 0.62), rf"\strut {KEY}")
    c.arrow((2.35, 4.9), (4.55, 4.9), color=COUNT)
    step(c, (3.45, 5.25), 1, "look up")
    c.arrow((8.75, 5.5), (10.6, 5.5), color=COUNT)
    step(c, (9.65, 5.85), 2, "draw")
    c.arrow((10.6, 4.75), (8.75, 4.75), color=COUNT)
    step(c, (9.65, 4.4), 3, "count")
    c.path([(1.25, 4.55), (1.25, 0.9)], color=COUNT, width=1.0)
    c.arrow((1.25, 0.9), (4.55, 0.9), color=COUNT)
    step(c, (2.9, 1.25), 4, "a second time")
    c.arrow((6.65, 2.55), (6.65, 1.65), color=COUNT)
    c.arrow((6.65, 2.55), (6.65, 3.45), color=COUNT)
    c.text((6.9, 2.55), r"\strut the same letters?", pos="right", gap=0, color=COUNT)
    molecule(c, ANISOLE, (12.0, 5.0), bond=0.72)
