"""P5, Chapter 5, fig:hcl-summary-map. One band, what is read from it, and the answer."""

from _p5_05 import FULL, SHAKE, TURN, figure, page, say, says
from _p5_ideas import box

H = 3.3


@figure("p5-05-summary-map", size=(FULL, H), kind="drawing",
        alt="On the left a tall box, one band. From it five arrows go to five boxes. The place of the middle gives the stiffness. The distances of the teeth give the length of the bond. The small twins give the isotopes. The areas of the teeth give the temperature. A needle or a hole gives the way in which the dipole swings.")
def draw(c):
    page(c, FULL, H)
    box(c, 1.7, 4.4, 2.6, 7.0, ["one band", "of a gas"], strong=True)
    rows = (("the place of the middle", "how stiff the bond is", SHAKE), ("the distances of the teeth", "how long the bond is", TURN), ("the small twins", "which isotopes", "#374151"),
            ("the areas of the teeth", "how warm the gas is", "#374151"), ("a needle, or a hole", "how the dipole swings", "#374151"))
    for k, (read, answer, colour) in enumerate(rows):
        y = 7.3 - 1.45 * k
        box(c, 10.9, y, 4.4, 0.95, answer, colour)
        c.arrow((3.1, y), (8.6, y), width=0.9)
        say(c, 5.8, y + 0.28, read, pos="center", color="mutedtext")
    says(c, 13.1, 0.35, "drawn")
