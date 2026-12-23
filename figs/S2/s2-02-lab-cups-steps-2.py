"""S2, Chapter 2, fig:thw-lab-cups-steps-2. Steps 4 to 7 of the lab: two cups on a high board, one in the refrigerator, and the water of each poured into a narrow cup."""

from _s2 import WATER, WATER_EDGE, Art, box, clock, number, page, person, strip, thing
from _s2_02 import cup, cup_in_sock, plate, reach

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-lab-cups-steps-2", size=(FULL, 3.1), kind="drawing",
        alt=("Three pictures. One: high on a board at the wall stand a bare plastic cup with a block of ice and a cup in a red woolly sock, "
             "and a clock hangs over them. Two: the third cup with a block of ice stands in the refrigerator. Three: the grandfather pours "
             "the water of a wide cup into a narrow cup. Two more narrow cups stand beside it, each with a little water."))
def lab_cups_steps_2(c):
    page(c, FULL, 3.1)
    hold = []


    def behind(k, b):
        if k == 2:
            hold.append(person(c, "grandfather", (b[0] + 1.9, b[1] + 1.05), 0.64, left=None, right=None, look=(0, -1.0), legs=False))


    one, two, three = strip(c, 3, FULL, 3.1, top=3.4, behind=behind)
    a, x, y = Art(c), one[0], one[1]
    a.shape(box(*one, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    clock(Art(c, (x + 2.95, y + 6.6), 0.85), 4, sector=60)
    a.shape(box(x + 0.25, y + 2.75, one[2] - 0.25, y + 3.05, 0.05), "#DDAE74", "#7A4B22", 1.4)
    for u in (0.8, 3.45):
        a.shape([(x + u - 0.12, y + 2.75), (x + u + 0.12, y + 2.75), (x + u + 0.12, y + 2.1)], "#DDAE74", "#7A4B22", 1.2)
    cup(Art(c, (x + 0.95, y + 3.2), 0.88), 0.75, 1.8, water=0.35, ice=0.12)
    cup_in_sock(Art(c, (x + 2.45, y + 3.12), 0.78))
    number(c, (x + 0.5, one[3] - 0.5), 1)
    x, y = two[0], two[1]
    a.shape(box(*two, 0.3), "#EAF3F8", "#C9B99C", 1.0)
    a.shape(box(two[0] + 0.15, two[1] + 0.15, two[2] - 0.15, two[3] - 0.15, 0.22), "#F8FCFE", "#9FB3C2", 1.4)
    a.stroke([(x + 0.15, y + 4.6), (two[2] - 0.15, y + 4.6)], "#8FA3B3", 2.4, soft=False)
    a.shape([(x + 0.5, y + 2.1), (two[2] - 0.5, y + 2.1), (two[2] - 0.15, y + 0.7), (x + 0.15, y + 0.7)], "#DCE9F1", "#8FA3B3", 1.4)
    thing(Art(c, (x + 1.35, y + 4.65), 0.8), "bottle", "plastic")
    thing(Art(c, (x + 2.95, y + 4.65), 0.8), "jar", "pottery")
    cup(Art(c, (x + 2.12, y + 1.3), 1.15), 0.75, 1.8, water=0.12, ice=0.03)
    number(c, (x + 0.5, two[3] - 0.5), 2)
    x, y = three[0], three[1]
    for k, wet in enumerate((0.75, 0.45, 0.3)):
        cup(Art(c, (x + 0.75 + 0.95 * k, y + 0.55), 0.8), 0.42, 1.7, water=wet)
    s = Art(c, (x + 2.95, y + 2.1))
    s.stroke([(0.1, 0.38), (-0.08, 0.05), (-0.18, -0.4), (-0.2, -1.15)], WATER_EDGE, 5.0)
    s.stroke([(0.1, 0.38), (-0.08, 0.05), (-0.18, -0.4), (-0.2, -1.15)], WATER, 3.2)
    cup(Art(c, (x + 3.75, y + 2.15), 0.82, turn=68), 0.75, 1.7, ice=0.2)
    reach(hold[0], "grandfather", -1, (x + 0.7, y + 2.1))
    reach(hold[0], "grandfather", 1, (x + 3.2, y + 3.05))
