"""I2, Chapter 7, fig:hmp-holes. The two kinds of holes between the oxygen ions of a spinel."""

from _i2_04 import model
from _i2_07 import SPINEL, near, page, panel, say, spinel
from chb.figlib import FULL, figure


@figure("i2-07-two-kinds-of-holes", size=(FULL, 2.75), aspect="auto", kind="crystal",
        alt="Two pieces of the same crystal of magnesium chromite. Left, magnesium with four oxygen at 196.6 pm, at the corners of a tetrahedron. Right, chromium with six oxygen at 199.3 pm, at the corners of an octahedron.")
def two_kinds_of_holes(c):
    page(c, FULL, 2.75)
    a = SPINEL["edge"]
    for x, metal, centre, words, far, count in ((3.4, "Mg", (0, 0, 0), "a hole with four", "196.6", 1), (10.0, "Cr", None, "a hole with six", "199.3", 2)):
        centre = centre or spinel()["Cr"][0]
        atoms = [("O", tuple(a * (u - v) for u, v in zip(q, centre, strict=True))) for q in near(centre, "O", 230)]
        panel(c, x - 3.25, 0.1, x + 3.25, 6.85)
        model(c, (x, 3.95), metal, atoms, 62 if metal == "Cr" else 24, 16, 0.0088, rm=0.42, r=0.36)
        say(c, x, 1.15, words, bold=True)
        say(c, x, 0.6, f"{['', 'four', 'six'][count]} oxygen at {far} pm", small=True)
