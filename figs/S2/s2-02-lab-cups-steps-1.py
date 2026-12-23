"""S2, Chapter 2, fig:thw-lab-cups-steps-1. Steps 1 to 3 of the lab: pour, let the ice wait, touch it once."""

from _s2 import Art, clock, jug, page, person, strip
from _s2_02 import cup, plate, reach
from _s2_ice import block

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-lab-cups-steps-1", size=(FULL, 3.1), kind="drawing",
        alt=("Three pictures at a table. One: the grandfather pours cold water from a clear plastic jug into the last of three wide plastic "
             "cups. The cups are a little more than half full. Two: three equal round blocks of ice lie on a plate, wet on the outside, and "
             "a clock on the wall shows ten minutes. Three: Mai touches one large block with the tip of a finger."))
def lab_cups_steps_1(c):
    page(c, FULL, 3.1)
    hold = []


    def behind(k, b):
        if k != 1:
            hold.append(person(c, ("grandfather", None, "mai")[k], (b[0] + (1.75 if k == 0 else 2.1), b[1] + (1.05 if k == 0 else 1.45)), 0.64, left=None, right=None, look=(0.4 if k == 0 else 0, -1.0), legs=False))


    one, two, three = strip(c, 3, FULL, 3.1, top=3.4, behind=behind)
    x, y = one[0], one[1]
    for k, wet in enumerate((1.05, 1.05, 0.55)):
        cup(Art(c, (x + 0.8 + 1.2 * k, y + 0.55), 0.72), 0.75, 1.7, water=wet)
    Art(c, (x + 3.45, y + 1.7)).stroke([(0.02, 0.5), (-0.12, 0.2), (-0.2, -0.7)], "#4C93B5", 6.0)
    Art(c, (x + 3.45, y + 1.7)).stroke([(0.02, 0.5), (-0.12, 0.2), (-0.2, -0.7)], "#A9DBF2", 4.0)
    jug(Art(c, (x + 3.3, y + 2.95), 0.62, turn=62, flip=True).sub((-0.2, -0.6)))
    reach(hold[0], "grandfather", -1, (x + 0.75, y + 2.0))
    reach(hold[0], "grandfather", 1, (x + 3.1, y + 2.75))
    x, y = two[0], two[1]
    clock(Art(c, (x + 2.12, y + 5.6), 0.95), 4, 10, sector=10)
    plate(Art(c, (x + 2.12, y + 1.55)), 1.95)
    for u, v in ((-0.62, 0.35), (0.66, 0.35), (0.02, -0.15)):
        block(Art(c, (x + 2.12 + u, y + 1.4 + v), 0.6), 0.03, "cup", puddle=0, wet=True)
    x, y = three[0], three[1]
    plate(Art(c, (x + 2.12, y + 1.25)), 1.75)
    block(Art(c, (x + 2.05, y + 1.05), 0.8), 0.05, "cup", puddle=1.35, wet=True)
    reach(hold[1], "mai", -1, (x + 0.85, y + 2.0))
    reach(hold[1], "mai", 1, (x + 2.75, y + 2.65), (x + 2.5, y + 2.25))
