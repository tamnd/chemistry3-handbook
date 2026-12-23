"""B1, Chapter 3, fig:ami-check-map. A side chain that is in no protein of the ribosome, and an empty map with four places."""

from _b1 import page
from _b1_03 import amino, graph

from chb.figlib import FULL, figure

PLACES = {"a": (62, 3.4), "b": (143, 3.8), "c": (84, -3.4), "d": (146, -3.7)}


@figure("b1-03-check-place-on-map", size=(FULL, 2.2), kind="graph",
        alt="At the left a side chain on a dark dot: two corners, then a carbon atom with two CH3 groups, and no other kind of atom. At the right "
            "an empty map with the volume to the right and the scale from water to oily upwards. Four places have letters: a at the upper left, "
            "b at the upper right, c at the lower left and d at the lower right.")
def draw(c):
    page(c, FULL, 2.2)
    amino(c, "Hle", 1.9, 1.5, b=0.75, common=False, plain=True, width=1.3)
    at = graph(c, 6.4, 1.3, 6.4, 3.4, (40, 172), (-5, 5), (60, 100, 140), (-4, 0, 4), r"volume in Å$^3$", "leaves water more easily",
               fy=lambda v: f"${v:+d}$" if v else "$0$", zero=True)
    for name, spot in PLACES.items():
        c.circle(at(*spot), 0.25, n=40, fill="white", color="accent", width=1.3)
        c.text(at(*spot), rf"\textit{{{name}}}", color="accent")
