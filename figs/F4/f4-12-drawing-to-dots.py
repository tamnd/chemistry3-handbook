"""F4, Chapter 12, fig:smi-dots. Aspirin as a skeletal formula, and as numbered points with lines."""

from _f4_12 import graph, molecules, page, skeleton

from chb.figlib import FULL, figure

ASPIRIN = molecules.structure("structures/aspirin.yaml")
assert (len(ASPIRIN.atoms), len(ASPIRIN.bonds)) == (13, 13)


@figure("f4-12-drawing-to-dots", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Aspirin twice. Left: the skeletal formula, a ring of six with two groups that hold four oxygen atoms. Right: the same molecule as 13 "
            "discs with the letters C and O, joined by single and double lines, with a number from 1 to 13 beside each disc.")
def drawing_to_dots(c):
    page(c, FULL, 2.35)
    skeleton(c, ASPIRIN, (3.0, 3.3), bond=0.92)
    c.arrow((5.7, 3.3), (6.7, 3.3), color="muted", width=1.6)
    graph(c, ASPIRIN, (10.0, 3.3), bond=0.98, r=0.21, numbers=True)
    c.text((3.0, 0.3), r"\strut the skeletal formula")
    c.text((10.0, 0.3), r"\strut 13 atoms and 13 bonds")
