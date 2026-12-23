"""B1, Chapter 3, fig:ami-build. An amino acid in four steps: carbon, four partners, the proton moves, the side chain."""

from _b1 import GROUPS, page
from _b1_03 import CUT, _go, amino, bar, bond, write

from chb.figlib import FULL, figure

Y = 1.8


def middle(c, x, left, right, top=True):
    c.label((x, Y), r"\mathrm{C}", pos="center")
    for angle, word in ((180, left), (0, right), (270, "H")):
        q = _go((x, Y), angle, 0.72)
        bond(c, (x, Y), q, 1, (CUT, CUT), "ink", 1.1)
        write(c, q, word, angle == 180)
    if top:
        bond(c, (x, Y), (x, Y + 0.72), 1, (CUT, CUT), "ink", 1.1)
        bar(c, x - 0.19, Y + 0.55, 0.38, 0.38, "muted")


@figure("b1-03-build-one-in-steps", size=(FULL, 1.6), kind="structure",
        alt="Four steps from left to right. Step 1: the letter C. Step 2: C has H2N at the left, COOH at the right, H below and an empty box "
            "above. Step 3: an arrow shows how the proton goes from COOH to the nitrogen, and now NH3+ and COO- stand there. Step 4: the box "
            "is filled with the side chain of serine, CH2OH, in green.")
def draw(c):
    page(c, FULL, 1.6)
    for k, x in enumerate((0.75, 3.35, 7.05, 11.15)):
        c.circle((x - (0.0 if k == 0 else 1.0), 3.72), 0.24, n=48, fill=None, color="ink", width=0.9)
        c.text((x - (0.0 if k == 0 else 1.0), 3.72), str(k + 1))
    c.label((0.75, Y), r"\mathrm{C}", pos="center")
    middle(c, 3.35, "NH2", "COOH")
    middle(c, 7.05, "NH3+", "COO-")
    t = [i / 24 for i in range(25)]
    a, b, m = (7.95, Y - 0.25), (6.3, Y - 0.25), (7.12, Y - 2.0)           # the way of the proton, under the molecule
    c.path([((1 - s) ** 2 * a[0] + 2 * s * (1 - s) * m[0] + s * s * b[0], (1 - s) ** 2 * a[1] + 2 * s * (1 - s) * m[1] + s * s * b[1])
            for s in t], color="accent", width=1.4, arrow="->")
    c.label((7.12, 0.32), r"\mathrm{H^+}", pos="center", color="accent")
    amino(c, "Ser", 11.15, Y, b=0.72, arm=0.72)
    assert GROUPS["polar"]
