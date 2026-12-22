"""F4, Chapter 4, fig:cpx-parts. The formula of the purple salt, with a word for each part."""

from _f4_complex import MARK, brackets, free, octahedron
from _f4_tags import COUNT, MINUS, PLUS, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f4-04-ion-with-partners", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, the ion of the purple salt: a cobalt with five ammonia and one chlorine, in square brackets with the "
            "charge 2+, and two chloride ions outside. Right, the formula CoCl(NH3)5 in square brackets, then Cl2. Lines go "
            "from its parts to the words metal, ligands, together: a complex ion, and free chloride ions.")
def ion_with_partners(c):
    page(c, FULL, 2.6)
    octahedron(c, 2.2, 3.75, "Co", ["Cl"] + ["NH3"] * 5, s=1.3, r=0.4, m=0.36)
    brackets(c, 2.2, 3.75, "2+", w=1.85, h=1.95, colour=MARK)
    free(c, (1.4, 0.95), "Cl", "-", r=0.36)
    free(c, (3.0, 0.95), "Cl", "-", r=0.36)
    y = 3.75
    parts = ((6.0, r"\big[", MARK), (6.45, r"\mathrm{Co}", PLUS), (7.2, r"\mathrm{Cl}", "#15803D"),
             (8.35, r"\mathrm{(NH_3)_5}", "#2563EB"), (9.35, r"\big]", MARK), (9.95, r"\mathrm{Cl_2}", MINUS))
    for x, words, colour in parts:
        c.label((x, y), words, pos="center", color=colour, size="large")
    for x, x1, top, words, colour in ((6.45, 6.45, 5.15, "the metal", PLUS), (9.95, 10.6, 5.15, "outside: free ions", MINUS)):
        c.segment((x, y + 0.4), (x1, top - 0.28), color=colour, width=0.8)
        c.text((x1, top), words, color=colour)
    c.path([(7.0, y - 0.45), (7.0, y - 0.65), (9.0, y - 0.65), (9.0, y - 0.45)], color=COUNT, width=0.9)
    c.segment((8.0, y - 0.65), (8.0, y - 0.95), color=COUNT, width=0.9)
    c.text((8.0, y - 1.2), "the ligands, 1 + 5 = 6", color=COUNT)
    c.path([(5.95, y - 1.7), (5.95, y - 1.95), (9.4, y - 1.95), (9.4, y - 1.7)], color=MARK, width=1.1)
    c.text((7.7, y - 2.25), "in square brackets: one ion, 2+", color=MARK)
