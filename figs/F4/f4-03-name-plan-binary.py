"""F4, Chapter 3, fig:sal-name-plan. Sodium chloride and calcium fluoride cut into the parts of their names."""

from _f4_tags import MARK, MINUS, PLUS, page, tag

from chb.figlib import WIDE, figure
from chb.figlib import elements as el


@figure("f4-03-name-plan-binary", size=(WIDE, 1.85), aspect="auto", kind="drawing",
        alt="Two names in parts. Sodium is the metal, unchanged, and stands for the ion with one positive charge; "
            "chlor and ide stand for the chloride ion. Calcium stands for the ion with two positive charges; fluor and "
            "ide stand for the fluoride ion. The notes say: the metal, unchanged; the front of the element; the ending.")
def name_plan_binary(c):
    page(c, WIDE, 1.85)
    for y, metal, plus, front, minus in ((3.15, "sodium", ("Na", 1), "chlor", ("Cl", -1)),
                                         (1.2, "calcium", ("Ca", 2), "fluor", ("F", -1))):
        first = y > 2
        tag(c, 1.0, y, metal, 2.9, PLUS, note="the metal, unchanged" if first else "", above=True)
        x = tag(c, 5.0, y, front, 2.3, MINUS, note="front of the element" if first else "", above=True)
        tag(c, x, y, "ide", 1.5, MARK, note="", above=True)
        if first:
            c.text((x + 1.62, y + 0.31), "the ending", pos="right", gap=0, color=MARK)
        for u, ion in ((2.45, plus), (6.9, minus)):
            c.arrow((u, y - 0.08), (u, y - 0.5), color="muted", width=0.9)
            c.label((u, y - 0.76), el.formula(*ion), pos="center")
