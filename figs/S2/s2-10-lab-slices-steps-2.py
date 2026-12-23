"""S2, Chapter 10, fig:wtr-lab-slices-steps-2. Steps 3 to 6 of the lab: the rack, five sleeps, the slices back on their lines."""

from _s2 import INK, Art, box, hand, number, page, person, strip
from _s2_10 import line_of, lying, rack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-lab-slices-steps-2", size=(FULL, 3.0), kind="drawing",
        alt="Three pictures. One: the grandfather lays a sheet of kitchen paper over three slices of apple on a wire rack. Two: five moons on a blue sky. "
            "Three: the three slices lie on their lines again, and Mai looks. The slices are smaller, and round each one is a gap.")
def lab_slices_steps_2(c):
    page(c, FULL, 3.0)
    def behind(k, b):
        x, y = b[0] + 2.12, b[1]
        if k == 0:
            hold.append(person(c, "grandfather", (x, y + 1.4), 0.55, left=(-1.95, 2.3), right=(1.95, 2.3), look=(0, -1.0), legs=False))
        elif k == 2:
            person(c, "mai", (x, y + 1.55), 0.72, left=(-1.75, 2.0), right=(1.75, 2.0), mood="o", look=(0, -1.0), legs=False)


    hold = []
    one, two, three = strip(c, 3, FULL, 3.0, top=2.9, behind=behind)
    a = Art(c, (one[0] + 2.12, one[1] + 1.55), 0.93)
    rack(a)
    for x in (-1.05, 0, 1.05):
        lying(a.sub((x, -0.1), 0.48))
    a.shape([(-1.55, 1.65), (1.55, 1.65), (1.62, 0.05), (0.6, 0.0), (-0.5, 0.07), (-1.62, 0.02)], "#FFFFFF", "#8C96A3", 1.2, opacity=0.85)
    for x in (-1.95, 1.95):
        hand(hold[0], "grandfather", (x, 2.3))
    x, y = two[0], two[1]
    a = Art(c)
    a.shape(box(*two, 0.3), "#5673A6", "#C9B99C", 1.0)
    for u, v in ((1.2, 5.0), (3.05, 5.0), (2.12, 3.6), (1.2, 2.2), (3.05, 2.2)):
        a.dot((x + u, y + v), 0.62, "#FFE28A")
        a.dot((x + u + 0.3, y + v + 0.14), 0.52, "#5673A6")
    for u, v in ((2.1, 6.4), (3.7, 3.7), (0.55, 3.6), (2.12, 1.0), (3.6, 6.5), (0.7, 0.9), (3.7, 1.0)):
        a.dot((x + u, y + v), 0.06, "#FFFFFF")
    number(c, (x + 0.5, two[3] - 0.5), 2)
    a = Art(c, (three[0] + 2.12, three[1] + 1.5))
    a.shape([(-2.0, -1.15), (2.0, -1.15), (1.85, 0.95), (-1.85, 0.95)], "#FFFFFF", "#5B6472", 1.3)
    for k, x in enumerate((-1.24, 0, 1.24)):
        q = a.sub((x, 0.2), 0.54)
        line_of(q.sub(warp=lambda u, v: (u, 0.55 * v)))
        lying(q, 1.0)
        c.text(a.T((x, -0.65))[0], rf"\textbf{{{k + 1}}}", size="Large", color=INK)
