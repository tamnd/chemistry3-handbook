"""S2, Chapter 10, fig:wtr-problem-thirsty. Mai with a book, Sam after a run, a plant that hangs."""

from _s2 import Art, floor, page, person, strip
from _s2_10 import forehead, plant, running_legs

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-problem-thirsty", size=(FULL, 2.8), kind="drawing",
        alt="Three pictures. One: Mai stands and reads a book. Two: Sam runs, and drops of sweat stand on his face. Three: the leaves of a plant in a pot "
            "hang down.")
def problem_thirsty(c):
    page(c, FULL, 2.8)
    one, two, three = strip(c, 3, FULL, 2.8)
    for b in (one, two, three):
        floor(c, b, 1.2)
    person(c, "mai", (one[0] + 2.3, one[1] + 0.55), 0.8, left=(-0.8, 2.6), right=(0.8, 2.6), look=(0, -1.0))
    q = Art(c, (one[0] + 2.3, one[1] + 2.35), 0.8)
    for s in (-1, 1):
        q.shape([(0, 0.0), (0.95 * s, 0.28), (0.95 * s, 1.2), (0, 0.92)], "#FFFFFF", "#5B6472", 1.3)
        for v in (0.42, 0.62, 0.82):
            q.stroke([(0.18 * s, v - 0.12), (0.78 * s, v + 0.06)], "#9AA3AF", 1.2, soft=False)
    at = (two[0] + 2.3, two[1] + 0.55)
    running_legs(Art(c, at, 0.8))
    forehead(person(c, "sam", at, 0.8, left=(-1.6, 2.6), right=(1.6, 3.1), look=(0.6, 0), legs=False))
    plant(Art(c, (three[0] + 2.12, three[1] + 0.6), 1.05), 0.0)
