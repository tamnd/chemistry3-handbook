"""S14, Chapter 1, fig:tie-ball-in-the-valley. The energy of two hydrogen atoms at 50, 74 and 200 pm. The moving figure
ball-in-the-valley has the same curve."""

from _s14_01 import MARK, PULL, PUSH, hydrogen, page, two_atoms, well

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-01-ball-in-the-valley", size=(FULL, 3.3), kind="graph",
        alt="The energy of two hydrogen atoms against the distance of their nuclei. From the right the curve falls to its lowest point, 4.75 eV below "
            "zero at 74 pm, and to the left of it the curve goes up steeply. Three dots mark 50 pm, 74 pm and 200 pm, and over the graph are the "
            "two atoms at each of these distances.")
def valley(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (0, 400), (-5, 1), box=(1.1, 0.75, 11.9, 5.6))
    f.axes("d", "E", "pm", "eV", xticks=(0, 50, 100, 150, 200, 250, 300, 350, 400), yticks=(-5, -4, -3, -2, -1, 0, 1))
    well(f, hydrogen, 30, 400)
    for d, colour, x in ((50, PUSH, 2.3), (74, MARK, 5.0), (200, PULL, 8.6)):
        e = hydrogen(d)
        two_atoms(c, x, 7.25, d, symbols=None, scale=0.0115, force={50: -0.55, 74: 0, 200: 0.5}[d])
        c.label((x, 6.35), rf"{d}\ \mathrm{{pm}}", pos="center", color=colour)
        f.point(d, e, color=colour, r=2.6)
        c.label(f(d + 22, e + 0.12) if d == 74 else f(d, e), f"{e:.2f}", pos={50: "left", 74: "right", 200: "below right"}[d], color=colour)
    c.text(f(395, 0), "far apart: zero", pos="above left", color="mutedtext")
