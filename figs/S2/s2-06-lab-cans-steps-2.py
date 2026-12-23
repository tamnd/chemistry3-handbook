"""S2, Chapter 6, fig:dew-lab-cans-steps-2. Steps 4 to 7 of the lab: wait, touch, wipe, look at the paper."""

from _s2 import INK, PEOPLE, Art, clock, page, person, strip, tube
from _s2_06 import paper, reach
from _s2_can import can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-lab-cans-steps-2", size=(FULL, 2.6), kind="drawing",
        alt=("Four pictures. One: the two cans stand on their white papers, and a clock shows that a quarter of an hour is over. One can "
             "has many tiny drops. Two: Mai touches the side of the can with the drops with one finger. Three: she wipes its side with a new piece of "
             "white paper, and the hand of the grandfather holds the can at its foot. Four: two pieces of paper lie on the table, one with "
             "a wet spot that is clear and one that is dry."))
def lab_cans_steps_2(c):
    page(c, FULL, 2.6)
    hold = []


    def behind(k, b):
        if k in (1, 2):
            hold.append(person(c, "mai", ((b[0] + b[2]) / 2, b[1] + 1.35), 0.55, left=None, right=None, look=(0, -1.0), legs=False))


    one, two, three, last = strip(c, 4, FULL, 2.6, top=2.75, behind=behind)
    x, y = (one[0] + one[2]) / 2, one[1]
    clock(Art(c, (x + 0.45, y + 4.6), 0.85), 4, 15, sector=15)
    for s, wet in ((-1, 0.15), (1, 0.0)):
        a = Art(c, (x + 0.76 * s, y + 1.1), 0.66)
        paper(a)
        can(a.sub((0, -0.02), 0.85), wet=wet)
    for k, box in ((0, two), (1, three)):
        x, y = (box[0] + box[2]) / 2, box[1]
        a = Art(c, (x - 0.35, y + 0.75), 0.9)
        paper(a)
        can(a.sub((0, -0.02), 0.8), wet=0.15)
        reach(hold[k], "mai", -1, (x - 1.3, y + 1.5))
        if k == 0:
            reach(hold[k], "mai", 1, (x + 0.78, y + 1.95), (x + 0.2, y + 1.75))
        else:
            Art(c, (x + 0.32, y + 1.6), 0.55, turn=80).shape([(-0.9, -0.35), (0.9, -0.4), (0.95, 0.35), (-0.85, 0.4)], "#FFFFFF", "#9AA3AF", 1.1)
            reach(hold[k], "mai", 1, (x + 0.62, y + 1.7))
            a = Art(c)                                      # the hand of the grandfather holds the can at its foot
            a.shape(tube([(x + 0.95, y + 0.7), (x + 0.5, y + 0.85), (x + 0.2, y + 0.95)], 0.28, 0.22), PEOPLE["grandfather"]["skin"], INK, 1.1)
            a.shape([(box[2] - 0.02, y + 0.42), (box[2] - 0.02, y + 0.86), (x + 0.86, y + 0.92), (x + 0.78, y + 0.55)], PEOPLE["grandfather"]["top"], INK, 1.1)
    x, y = (last[0] + last[2]) / 2, last[1]
    paper(Art(c, (x, y + 1.95), 1.1), wet="#DDF2FC", dry=False)
    paper(Art(c, (x, y + 0.8), 1.2))
