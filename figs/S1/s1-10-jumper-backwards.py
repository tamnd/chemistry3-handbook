"""S1, Chapter 10, fig:frm-jumper-backwards. The opening: a path that goes back from a jumper to a ball of yarn and to a sheep."""

from _s1 import CM, Art, ground, page, person, spline
from _s1_10 import EARTH, GRASS, jumper, sheep, yarn

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-jumper-backwards", size=(FULL, 3.3), kind="drawing",
        alt="Mai and her grandfather stand on a green field in front. Mai holds up a red jumper. A path goes from the jumper back to a red ball of yarn, "
            "and from there farther back to a white sheep on a hill.")
def jumper_backwards(c):
    page(c, FULL, 3.3)
    b = (0.05, 0.05, 13.4, CM * 3.3 - 0.05)
    a = ground(c, *b, floor=5.3, wall="#E4F3FA", under=GRASS)
    a.shape(spline([(7.2, 5.25), (9.0, 6.35), (11.0, 6.65), (12.9, 6.2), (13.33, 5.7), (13.33, 5.0), (12.6, 5.0), (10, 4.95)]), "#A9D39A", None)
    a.stroke([(6.3, 1.0), (8.2, 0.9), (10.2, 1.5), (10.9, 2.9), (9.6, 4.1), (9.7, 5.0), (10.6, 5.6)], EARTH, 15.0)
    a.stroke([(6.3, 1.0), (8.2, 0.9), (10.2, 1.5), (10.9, 2.9), (9.6, 4.1), (9.7, 5.0), (10.6, 5.6)], "#E8CFA6", 10.0)
    sheep(Art(c, (11.35, 5.75), 0.62), face=-1)
    yarn(Art(c, (10.3, 1.6), 1.0), 0.95)
    person(c, "grandfather", (1.75, 1.0), 0.72, left=(-1.15, 2.2), right=(1.15, 2.2), look=(0.8, -0.2))
    jumper(Art(c, (6.85, 1.15), 1.2))
    p = person(c, "mai", (4.1, 0.55), 0.72, left=(-1.1, 2.0), right=(2.35, 3.9), mood="o", look=(0.9, 0.4))
    p.dot((2.35, 3.9), 0.25, "#F4CFA6", "#2B2B33", 1.1)
