"""S2, Chapter 1, fig:pud-lab-star-steps-2. Steps 4 to 6 of the lab: the bowl over one star, a quarter of an hour, the look."""

from _s2 import _s1, Art, bowl_over, floor, page, person, star, strip, tray
from _s2_01 import quarter

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-lab-star-steps-2", size=(FULL, 3.1), kind="drawing",
        alt="Three pictures. One: the grandfather sets a small clear bowl over the right star on the tray. Two: a clock shows that a quarter of an hour "
            "goes by, and Mai and Sam read a book. Three: Mai and Sam look. The star under the bowl is still there, and of the open star only the middle "
            "is left.")
def lab_star_steps_2(c):
    page(c, FULL, 3.1)
    def behind(k, b):
        if k == 0:
            hold.append(person(c, "grandfather", (b[0] + 1.75, b[1] + 1.05), 0.64, left=None, right=None, look=(0.6, -1.0), legs=False))
        elif k == 2:
            person(c, "mai", (b[0] + 1.15, b[1] + 1.75), 0.56, left=None, right=None, look=(0.3, -1.0), mood="o", legs=False)
            person(c, "sam", (b[0] + 3.05, b[1] + 1.75), 0.56, left=None, right=None, look=(-0.3, -1.0), mood="o", legs=False)


    hold = []
    boxes = strip(c, 3, FULL, 3.1, top=3.4, behind=behind)
    for k in (0, 2):
        x, y = boxes[k][0], boxes[k][1]
        tray(Art(c, (x + 2.12, y + 1.35)), 1.95, 1.1)
        star(Art(c, (x + 1.2, y + 1.3), 0.62), 1.0 if k == 0 else 0.42)
        star(Art(c, (x + 3.02, y + 1.3), 0.62))
        bowl_over(Art(c, (x + 3.02, y + 1.18)), 0.92)
    x, y = boxes[0][0], boxes[0][1]
    a = hold[0]
    _s1._arm(a, "grandfather", (0.72, 3.62), ((x + 3.3 - a.at[0]) / a.s, (y + 2.1 - a.at[1]) / a.s), 1)
    x, y = boxes[1][0], boxes[1][1]
    floor(c, boxes[1], 1.5)
    quarter(Art(c, (x + 2.4, y + 6.2), 1.1), 1)
    person(c, "mai", (x + 1.2, y + 0.55), 0.56, left=(-0.7, 1.9), right=(1.15, 2.1), look=(0.8, -1.0))
    person(c, "sam", (x + 3.05, y + 0.55), 0.56, left=(-1.15, 2.1), right=(0.7, 1.9), look=(-0.8, -1.0))
    q = Art(c, (x + 2.12, y + 1.35), 0.8)
    for s in (-1, 1):
        q.shape([(0, 0.0), (0.95 * s, 0.28), (0.95 * s, 1.2), (0, 0.92)], "#FFFFFF", "#5B6472", 1.3)
        for v in (0.42, 0.62, 0.82):
            q.stroke([(0.18 * s, v - 0.12), (0.78 * s, v + 0.06)], "#9AA3AF", 1.2, soft=False)
