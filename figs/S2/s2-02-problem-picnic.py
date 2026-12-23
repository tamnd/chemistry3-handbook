"""S2, Chapter 2, fig:thw-problem-picnic. A picnic in the Sun: a jug, a towel, a warm stone, the shade of a tree."""

from _s2 import CM, Art, floor, jug, page, person, spline, the_sun, thing, yard
from _s2_01 import cloths, grass

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-problem-picnic", size=(FULL, 3.0), kind="drawing",
        alt=("A meadow on a sunny day. In the middle Mai and the grandfather stand behind a clear plastic jug of water and a folded yellow "
             "towel. On the left a flat grey stone lies in the full Sun. On the right a tree throws a dark green shade on the grass."))
def problem_picnic(c):
    page(c, FULL, 3.0)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 3.0 - 0.05)
    yard(c, b, 4.1)
    floor(c, b, 4.1, under="#BFE0AE")
    the_sun(Art(c, (2.6, 6.5), 0.85))
    a = Art(c)
    a.shape(spline([(8.9, 1.3), (9.3, 2.7), (10.9, 3.2), (12.6, 2.9), (13.25, 1.9), (12.6, 0.9), (10.8, 0.55)]), "#7FB56C", None)
    a.shape(spline([(10.75, 2.2), (10.95, 3.5), (10.85, 4.8), (11.65, 4.8), (11.55, 3.5), (11.85, 2.2), (11.3, 2.05)]), "#A9754A", "#5E3A1B", 1.4)
    a.shape(spline([(9.2, 4.6), (8.9, 5.6), (9.5, 6.6), (10.6, 7.2), (11.8, 7.2), (12.9, 6.5), (13.2, 5.4), (12.8, 4.55), (11.9, 4.3), (11.2, 4.6), (10.2, 4.3)]), "#5FA35A", "#2F6B36", 1.5)
    thing(Art(c, (2.6, 1.1), 1.35), "stone", "stone")
    person(c, "grandfather", (5.0, 2.7), 0.46, left=(-0.95, 1.9), right=(0.95, 1.9), look=(0.6, -0.5))
    person(c, "mai", (8.0, 2.7), 0.52, left=(-0.95, 1.9), right=(0.95, 1.9), look=(-0.6, -0.8))
    jug(Art(c, (5.85, 0.75), 0.8))
    cloths(Art(c, (7.9, 0.75), 0.85), "fold", wet=False)
    grass(a, (0.7, 4.3, 9.3, 12.9), 0.5)
