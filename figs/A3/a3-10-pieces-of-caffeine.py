"""A3, Chapter 10: pieces of caffeine."""

from _a3_10 import WRONG, lines, page
from chb.figlib import FULL, figure, molecules


@figure("a3-10-pieces-of-caffeine", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="The skeletal formula of caffeine with two marked parts of the six-ring. One part has a nitrogen, its methyl group, a "
            "carbon and an oxygen, and is the first loss. The other is a carbon and an oxygen beside it, the second loss. Beside "
            "the formula stand the losses 57.02 and 27.99 with their formulas.")
def pieces_of_caffeine(c):
    page(c, FULL, 2.75)
    d = molecules.skeletal(c, molecules.structure("structures/caffeine.yaml"), at=(5.2, 2.0), bond=1.05, highlight=(9, 10, 11, 12))
    for i in (6, 7):
        c.circle(d.at[i], 0.27, fill=None, color=WRONG, width=1.3)
    a, b = d.at[6], d.at[7]
    for s in (-0.27, 0.27):
        c.segment((a[0] + s, a[1] - 0.05), (b[0] + s, b[1] + 0.05), color=WRONG, width=1.3)
    lines(c, 8.0, 5.2, ["first loss, 57.02", r"$\mathrm{C_2H_3NO}$, on the light band", "195.0877 to 138.0662"], pos="right", down=0.5)
    lines(c, 8.0, 2.9, ["second loss, 27.99", "CO, in the red ring", "138.0662 to 110.0712"], WRONG, "right", 0.5)
