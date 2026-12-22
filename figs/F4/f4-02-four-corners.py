"""F4, Chapter 2, fig:sym-corners. The four corners of a symbol and the place in front of it, each with its question."""

from _f4_signs import COUNT, MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

GREY = "#475569"
PLACES = ((4.95, 3.55, "18", PLUS, "mass number", "protons and neutrons", 4.0, 4.55), (4.95, 1.55, "8", GREY, "atomic number", "protons", 4.0, 1.55),
          (8.4, 3.55, "2-", MINUS, "charge", "of the whole particle", 9.4, 4.55), (8.4, 1.55, "2", COUNT, "number of atoms", "of this element", 9.4, 1.55))


@figure("f4-02-four-corners", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A large letter O with a number at each corner and one in front. Upper left 18, the mass number. Lower left 8, the atomic "
            "number. Upper right 2 minus, the charge of the whole particle. Lower right 2, the number of atoms. In front 3, the number "
            "of particles.")
def four_corners(c):
    page(c, FULL, 2.3)
    c.text((6.68, 2.62), r"\fontsize{62}{62}\selectfont O", box=(1.9, 1.7))
    for x, y, words, colour, name, note, tx, ty in PLACES:
        c.rounded_rect(x - 0.5, y - 0.42, x + 0.5, y + 0.42, 0.1, fill=tint(colour, 0.86), color=colour, width=1.0)
        c.label((x, y), words.replace("2-", "2{-}"), pos="center", color=colour, size="Large")
        side = "left" if tx < 6 else "right"
        c.text((tx, ty + 0.2), STRUT + name, pos=side, gap=0, color=colour)
        c.text((tx, ty - 0.25), STRUT + note, pos=side, gap=0, color="mutedtext")
    c.rounded_rect(3.1, 2.12, 4.1, 3.08, 0.1, fill=tint(MARK, 0.86), color=MARK, width=1.0)
    c.label((3.6, 2.6), "3", pos="center", color=MARK, size="Large")
    c.text((2.85, 2.8), STRUT + "number of", pos="left", gap=0, color=MARK)
    c.text((2.85, 2.35), STRUT + "whole particles", pos="left", gap=0, color=MARK)
    c.text((6.68, 0.5), STRUT + "three peroxide ions, made of the heavy isotope oxygen-18")
