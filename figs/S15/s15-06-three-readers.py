"""S15, Chapter 6, fig:lou-three-readers. One equation, and three people who read it aloud."""

from _s15 import COUNTS, GREY, MARK, TWO, page
from _s15_06 import eq, person, says, write

from chb.figlib import FULL, figure

SAY = ((2.35, MARK, ("Two molecules and", "one molecule become", "two molecules.")), (6.75, TWO, ("Two moles and", "one mole become", "two moles.")),
       (11.15, COUNTS, ("Two grams and", "one gram become", "two grams.")))


@figure("s15-06-three-readers", size=(FULL, 2.35), kind="drawing",
        alt="The equation 2 H2 plus O2 to 2 H2O on top, and three readers under it. The first says: two molecules and one molecule become two molecules. "
            "The second says: two moles and one mole become two moles. The third says: two grams and one gram become two grams.")
def f(c):
    page(c, FULL, 2.35)
    write(c, 6.75, 5.35, eq("2 H2 + O2 -> 2 H2O"), "LARGE")
    for x, colour, lines in SAY:
        person(c, x, 0.2, colour, h=1.5)
        says(c, x, 3.45, 4.0, 1.7, lines, (x, 1.75), GREY)
