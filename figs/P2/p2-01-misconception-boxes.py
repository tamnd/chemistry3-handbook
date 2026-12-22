"""P2, Chapter 1, fig:eqp-misconception-boxes. One box before, and three offers for the box after."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ALT = ("Four boxes. The first is the start: two nitrogen molecules and six hydrogen molecules. Box A has two large molecules, "
       "each with two nitrogen atoms and six hydrogen atoms. Box B has four ammonia molecules, each with one nitrogen "
       "atom and three hydrogen atoms. Box C has two ammonia molecules.")

BEFORE = {"N2": 2, "H2": 6}
GLUED = {"N2H6": [("N", -0.52, 0), ("N", 0.52, 0), ("H", -0.95, 0.72), ("H", -0.95, -0.72), ("H", -1.42, 0),
                  ("H", 0.95, 0.72), ("H", 0.95, -0.72), ("H", 1.42, 0)]}
AFTER = [("A", {"N2H6": 2}, 4), ("B", {"NH3": 4}, 9), ("C", {"NH3": 2}, 12)]
assert ch.react(BEFORE, {"N2": 1, "H2": 3}, {"NH3": 2}) == {"NH3": 4}
ch.conserved(BEFORE, {"NH3": 4})
ch.conserved(BEFORE, {"N2H6": 2})
assert ch.atoms_of("N2")["N"] * 2 == 2 * ch.atoms_of("NH3")["N"] + 2                   # box C has lost two nitrogen atoms


@figure("p2-01-misconception-boxes", size=(FULL, 1.85), alt=ALT, kind="particles")
def misconception_boxes(c):
    w, h, r = 3.6, 4.0, 0.3
    ch.fill(c, ch.box(c, 0, 0, w, h), BEFORE, r=r, seed=3, gap=0.25)
    c.text((w / 2, h + 0.45), "before")
    c.arrow((w + 0.2, h / 2), (w + 1.2, h / 2), width=1.2)
    for i, (name, contents, seed) in enumerate(AFTER):
        x = w + 1.4 + i * (w + 0.45)
        ch.fill(c, ch.box(c, x, 0, x + w, h), contents, r=r, seed=seed, gap=0.35, shapes=GLUED)
        c.text((x + w / 2, h + 0.45), f"after: {name}")
