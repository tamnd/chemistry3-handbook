"""T3, Chapter 4, fig:svt-three-jars. The two plants of the home lab."""

from _t3 import WATER, arrow, page, words
from _t3_04 import glass, grains

from chb.figlib import figure


@figure("t3-04-three-jars-of-sand", size=(5.3, 3.6), kind="drawing",
     alt="Two rows. Row A: three jars with sand, each gets its own water from above, and all three go into one collecting jar and a wide dish A. Row B: water goes into the first jar only, then from jar to jar, and from the third into a collecting jar and dish B. The water in row B gets darker from jar to jar.")
def three(c):
    page(c, 5.3, 3.6)
    pale = (0.8, 0.62, 0.45)
    for row, y in (("A", 5.15), ("B", 0.95)):
        words(c, 0.45, y + 1.0, row, size="large")
        for k in range(3):
            x = 2.0 + 2.35 * k
            glass(c, x, y, 1.35, 1.75, 0.68, pale=0.8 if row == "A" else pale[k])
            grains(c, x, y + 0.02, 1.25, 0.55)
            words(c, x, y - 0.3, f"{row}{k + 1}", size="small")
            if row == "A" or k == 0:
                arrow(c, [(x, y + 2.75), (x, y + 1.95)], "mass", WATER)
                words(c, x, y + 3.0, "100 g", colour=WATER, size="small")
            if row == "B":
                arrow(c, [(x + 0.4, y + 1.5), (x + 0.4, y + 2.45), (x + 2.0, y + 2.45), (x + 2.0, y + 1.85)], "mass", WATER)
            elif k == 2:
                c.path([(2.0 + 0.95, y + 0.9), (2.0 + 0.95, y + 2.45), (x + 0.95, y + 2.45)], color=WATER, width=1.0)
                c.segment((2.0 + 2.35 + 0.95, y + 0.9), (2.0 + 2.35 + 0.95, y + 2.45), color=WATER, width=1.0)
                arrow(c, [(x + 0.95, y + 0.9), (x + 0.95, y + 2.45), (x + 2.35, y + 2.45), (x + 2.35, y + 1.85)], "mass", WATER)
        x = 9.05
        glass(c, x, y, 1.35, 1.75, 0.85 if row == "A" else 0.3, pale=0.8 if row == "A" else 0.4)
        words(c, x, y - 0.3, f"water {row}", size="small")
        arrow(c, [(9.95, y + 0.35), (10.65, y + 0.35)], "mass", WATER)
        glass(c, 11.95, y, 2.3, 0.6, 0.35, pale=0.8 if row == "A" else 0.4)
        words(c, 11.95, y - 0.3, f"dish {row}, 20 g", size="small")
