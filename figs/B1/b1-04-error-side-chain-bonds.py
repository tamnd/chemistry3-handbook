"""B1, Chapter 4, fig:pep-error. The wrong helix, with bonds between side chains, beside the right one."""

from _b1 import STRUT, cross, hook, page
from _b1_04 import arc, dotted, ladder
from chb.figlib import FULL, figure


@figure("b1-04-error-side-chain-bonds", size=(FULL, 2.35), kind="structure",
        alt="Twice the same eight residues in a row, each with an H and an O above and a side chain R below. In the left drawing dotted arcs go below from the side "
            "chain of 1 to that of 5, 2 to 6, 3 to 7 and 4 to 8, and the drawing has a cross. In the right drawing dotted arcs go above from the "
            "O of 1 to the H of 5, 2 to 6, 3 to 7 and 4 to 8, and it has a hook.")
def draw(c):
    page(c, FULL, 2.35)
    for x, right in ((0.6, False), (7.45, True)):
        at = ladder(c, 8, x, 2.4, 0.78, [(i, i + 4) for i in range(1, 5)] if right else (), sides=True, r=0.22, high=1.2)
        if not right:
            for i in range(1, 5):
                p, q = at[i, "R"], at[i + 4, "R"]
                dotted(c, arc((p[0], p[1] - 0.25), (q[0], q[1] - 0.25), -0.8), step=0.12)
        (hook if right else cross)(c, x + 0.1, 5.4, 0.2)
        c.text((x + 0.45, 5.4), STRUT + ("backbone to backbone" if right else "side chain to side chain"), pos="right", gap=2)
