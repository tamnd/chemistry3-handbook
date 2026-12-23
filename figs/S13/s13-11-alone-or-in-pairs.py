"""S13, Chapter 11, fig:fam-alone-or-in-pairs. The same number of atoms, as argon and as chlorine."""

from _s13 import page
from _s13_11 import ball, pair

from chb.figlib import FULL, figure

SINGLE = ((1.0, 4.3), (2.4, 5.0), (3.9, 4.4), (5.3, 5.1), (1.5, 3.1), (3.0, 3.3), (4.6, 3.2), (5.6, 3.7), (0.9, 1.9), (2.3, 1.7), (3.8, 2.0), (5.3, 1.8))
PAIRS = ((1.4, 4.7, 20), (3.6, 4.9, 100), (5.4, 4.2, 150), (1.6, 2.5, 60), (3.5, 2.8, 10), (5.3, 2.0, 80))
assert len(SINGLE) == 2 * len(PAIRS) == 12


@figure("s13-11-alone-or-in-pairs", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two boxes with twelve atoms each. In the left one twelve argon atoms are all single. In the right one twelve chlorine atoms form six pairs.")
def alone(a, b):
    for c, names in ((a, "argon, 12 atoms"), (b, "chlorine, 12 atoms")):
        c.view(0, 6.5, 0, 6.3)
        c.rounded_rect(0.2, 1.1, 6.3, 5.7, 0.1, color="ink", width=1.0)
        c.text((3.25, 0.6), names, pos="center")
    for x, y in SINGLE:
        ball(a, x, y, "Ar", 0.4)
    for x, y, t in PAIRS:
        pair(b, x, y, "Cl", 0.4, turn=t)
