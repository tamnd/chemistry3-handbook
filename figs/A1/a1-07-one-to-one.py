"""A1, Chapter 7, fig:edt-one-to-one. Four metals with two, three and four charges, and one claw for each."""

from _a1_07 import AL, CA, INK, STRUT, ZN, claw, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ROWS = (("Ca", 2, "Ca", CA), ("Zn", 2, "Zn", ZN), ("Al", 3, "Al", AL), ("Th", 4, "Th", INK))


def sign(z):
    return "" if z == 0 else "^-" if z == -1 else f"^{abs(z)}-" if z < 0 else f"^{z}+"


@figure("a1-07-one-to-one", size=(FULL, 2.2), aspect="auto", kind="particles",
        alt="Calcium and zinc with two charges, aluminium with three and thorium with four. Each one sits in one claw. The complexes have two minus charges, two minus "
            "charges, one minus charge and none.")
def one(c):
    page(c, FULL, 2.2)
    for k, (name, z, kind, colour) in enumerate(ROWS):
        x = 1.75 + 3.32 * k
        c.label((x, 5.2), ch.tex(f"{name}^{z}+"), pos="center", gap=0, color=colour, size="normalsize")
        c.text((x, 4.7), STRUT + f"{z} charges", color="mutedtext")
        claw(c, x, 2.9, 1.3, f"\\mathrm{{{name}}}", kind)
        c.label((x, 1.05), ch.tex(f"{name}Y{sign(z - 4)}"), pos="center", gap=0, size="normalsize")
        c.text((x, 0.4), STRUT + "one claw")
