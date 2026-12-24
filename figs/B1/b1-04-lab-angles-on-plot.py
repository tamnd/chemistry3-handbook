"""B1, Chapter 4, fig:pep-lab-plot. The empty plot for the data lab with the two boxes of step 5."""

from _b1 import STRUT, page
from _b1_03 import bar
from _b1_04 import HELIX, STRAND, angles, ramachandran
from chb.figlib import WIDE, figure

BOX = {"H": (-100, -45, -65, -15, HELIX), "E": (-160, -75, 90, 180, STRAND)}


@figure("b1-04-lab-angles-on-plot", size=(WIDE, 3.5), kind="graph",
        alt="An empty square plot with phi from minus 180 to 180 across and psi from minus 180 to 180 up, with a line at each 60 degrees. A box with the "
            "letter H goes from minus 100 to minus 45 in phi and from minus 65 to minus 15 in psi. A box with the letter E goes from minus 160 to "
            "minus 75 in phi and from 90 to 180 in psi.")
def draw(c):
    page(c, WIDE, 3.5)
    at = ramachandran(c, 1.9, 1.25, 6.9, None, ticks=60)
    row = "".join(next((k for k, (a, b, d, e, _) in BOX.items() if a <= round(p) <= b and d <= round(q) <= e), ".") for p, q in angles().values())
    assert row[21:32] == "H" * 11 and row[0:6] == "E" * 6, row
    for k, (a, b, d, e, colour) in BOX.items():
        p, q = at(a, d), at(b, e)
        bar(c, *p, q[0] - p[0], q[1] - p[1], colour, None, 1.6)
        c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), STRUT + k, color=colour)
