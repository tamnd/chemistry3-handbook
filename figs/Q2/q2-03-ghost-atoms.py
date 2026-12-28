"""Q2, Chapter 3, fig:bas-ghosts. The three runs of the counterpoise sum. The shape is data/Q2/two-waters, shape.csv."""
from _q2_03 import FULL, HYBRID, STRUT, card, figure, page, pair


@figure("q2-03-ghost-atoms", size=(FULL, 1.75), kind="drawing",
        alt="Three panels. Left, the pair of water molecules. Middle, only the first molecule, and dashed empty rings where the atoms of the second one were. Right, only the second molecule, and dashed empty rings where the atoms of the first one were.")
def ghosts(c):
    page(c, FULL, 1.75)
    for k, (which, name) in enumerate((((1, 2), "the pair"), ((1,), "the first molecule"), ((2,), "the second molecule"))):
        x0 = 0.05 + 4.5 * k
        card(c, x0, 0.9, x0 + 4.35, 4.35)
        q, _ = pair(c, (x0 + 2.18, 2.6), 0.9, which=which)
        for i, p in enumerate(q):
            if 1 + i // 3 not in which:
                c.circle(p, 0.33 if i % 3 == 0 else 0.23, color=HYBRID, width=1.1, dash="dashed")
        c.text((x0 + 2.18, 0.4), STRUT + name)
