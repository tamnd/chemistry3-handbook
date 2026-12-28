"""Q2, Chapter 12, fig:err-problem-paper. A poor reaction for acetone, and three molecules for a better one."""
from _q2_12 import BAD, FULL, GOOD, STRUT, card, figure, lines, middle, page, structure


@figure("q2-12-problem-paper-reaction", size=(FULL, 3.1), kind="molecule-3d",
        alt="Above, ten single atoms, 3 C, 6 H and O, and an arrow to acetone. Below, drawings of acetaldehyde, formaldehyde and acetone, each with its name.")
def chart(c):
    page(c, FULL, 3.1)
    from chb.figlib import elements
    from chb.figlib import molecules as chem
    lines(c, 0.2, 7.5, "a poor reaction: ten free atoms", pos="right", color=BAD)
    c.fixed = 1.0
    for i, s in enumerate("CCCHHHHHHO"):
        r = 0.22 if s == "H" else 0.32
        elements.atom(c, (0.7 + 0.72 * i, 5.9), s, r, "symbol")
    c.arrow((7.9, 5.9), (9.0, 5.9), color="ink", width=1.4)
    middle(c, structure("structures/acetone.yaml"), 20, 15, 0.6, (11.0, 5.9))
    c.segment((0.1, 4.35), (13.36, 4.35), color="light", width=0.8)
    lines(c, 0.2, 3.95, "three molecules for a better one", pos="right", color=GOOD)
    for x, n, name in ((2.3, "ethanal", "acetaldehyde"), (6.7, "formaldehyde", "formaldehyde"), (11.0, "acetone", "acetone")):
        chem.skeletal(c, structure(f"structures/{n}.yaml"), at=(x - (0.75 if n != "formaldehyde" else 0.4), 1.9), letters="all")
        lines(c, x, 0.4, name)
