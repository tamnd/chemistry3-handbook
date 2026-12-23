"""S1, Chapter 9, fig:grn-problem-which-jar. Problem: four tilted jars. The water in jars 2 and 4 is drawn wrong."""

from _s1 import Art, number, page
from _s1_09 import jar

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-problem-which-jar", size=(FULL, 2.4), kind="drawing",
        alt="Four closed jars, all tilted, with the numbers 1 to 4. In jar 1 the top of the water is flat. In jar 2 the top of the water has tilted with "
            "the jar. In jar 3 the top of the sand has tilted with the jar. In jar 4 the top of the water has a steep slope.")
def problem_which_jar(c):
    page(c, FULL, 2.4)
    for k, (what, turn) in enumerate((("water", 24), ("slant", -24), ("sand", 24), ("steep", -24))):
        x = 1.72 + 3.34 * k
        q = Art(c, (x, 3.6), 1.15, turn=turn)
        a = q.sub((0, -1.2))
        if what in ("water", "sand"):
            jar(a, what, part=0.4)
        else:
            jar(a, "water", part=0.4, wrong=-24.0 if what == "slant" else 26.0)
        number(c, (x, 0.75), k + 1)
