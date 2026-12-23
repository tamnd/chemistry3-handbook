"""S2, Chapter 10, fig:wtr-lab-slices-steps-1. Steps 1 and 2 of the lab: the slices are cut, and Sam draws the lines."""

from _s2 import _s1, INK, Art, page, person, strip, tube
from _s2_10 import line_of, lying

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-lab-slices-steps-1", size=(FULL, 3.1), kind="drawing",
        alt="Two pictures at a table. One: the grandfather stands behind a wooden board with three slices of apple. Each slice has a hole in the middle, "
            "and no knife is on the table. Two: the slices lie on a sheet of paper with the numbers 1, 2 and 3. Sam draws a line round slice 2 with a "
            "pencil. Slice 1 has its line already.")
def lab_slices_steps_1(c):
    page(c, FULL, 3.1)
    def behind(k, b):
        x, y = b[0] + 3.29, b[1]
        if k == 0:
            person(c, "grandfather", (x, y + 1.3), 0.7, left=(-1.9, 1.95), right=(1.9, 1.95), look=(0, -1.0), legs=False)
        else:
            hold.append(person(c, "sam", (x, y + 1.35), 0.8, left=(-1.7, 2.15), right=None, look=(0.2, -1.0), legs=False))


    hold = []
    one, two = strip(c, 2, FULL, 3.1, top=2.95, behind=behind)
    a = Art(c, (one[0] + 3.29, one[1] + 1.5))
    a.made([(-2.85, -0.95), (2.85, -0.95), (2.55, 0.85), (-2.55, 0.85)], "wood", 0)
    a.shape([(-2.85, -0.95), (2.85, -0.95), (2.85, -1.15), (-2.85, -1.15)], "#C08F55", "#7A4B22", 1.2)
    for x in (-1.6, 0, 1.6):
        lying(a.sub((x, 0), 0.72))
    a = Art(c, (two[0] + 3.29, two[1] + 1.45))
    a.shape([(-2.9, -1.2), (2.9, -1.2), (2.6, 1.05), (-2.6, 1.05)], "#FFFFFF", "#5B6472", 1.3)
    for k, x in enumerate((-1.7, 0, 1.7)):
        q = a.sub((x, 0.25), 0.72)
        if k < 2:
            line_of(q.sub(warp=lambda u, v: (u, 0.55 * v)))
        lying(q)
        c.text(a.T((x, -0.7))[0], rf"\textbf{{{k + 1}}}", size="Large", color=INK)
    p, s = hold[0], hold[0].s
    tip, end = (two[0] + 3.29 + 0.76, two[1] + 1.72), (two[0] + 3.29 + 1.25, two[1] + 2.95)
    Art(c).shape(tube([tip, end], 0.06, 0.2), "#F6C34C", INK, 1.2)
    _s1._arm(p, "sam", (0.72, 3.62), ((tip[0] + 0.3 - p.at[0]) / s, (tip[1] + 0.75 - p.at[1]) / s), 1)
