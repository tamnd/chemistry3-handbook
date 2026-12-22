"""F4, Preface, fig:f4-four-ways. Aspirin as a name, a formula, a drawing and a line, with a two-way arrow between each two."""

from _f4_skel import skeleton
from _f4_tags import COUNT, MARK, STRUT, page

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
W, H, HIGH = 5.0, 2.35, 2.5
LEFT, RIGHT, LOW, UP = 0.05, 8.35, 0.1, 3.75


@figure("f4-00-four-ways", size=(FULL, HIGH), aspect="auto", kind="structure",
        alt="Four boxes at the corners of a square, all about aspirin. The name: 2-(acetyloxy)benzoic acid. The formula: C9H8O4. The "
            "drawing: a benzene ring with the groups COOH and OCOCH3 on neighbouring corners. The line: CC(=O)Oc1ccccc1C(=O)O. A "
            "two-way arrow joins each box to each of the three others.")
def four_ways(c):
    page(c, FULL, HIGH)
    c.fixed = 1.0
    ends = {"name": (LEFT, UP), "formula": (RIGHT, UP), "drawing": (LEFT, LOW), "line": (RIGHT, LOW)}
    for head, (x, y) in ends.items():
        c.rounded_rect(x, y, x + W, y + H, 0.12, fill="white", color=MARK, width=1.0)
        c.text((x + 0.2, y + H - 0.32), STRUT + "the " + head, pos="right", gap=0, color=MARK)
    c.text((LEFT + W / 2, UP + 1.25), STRUT + "2-(acetyloxy)benzoic acid")
    c.text((LEFT + W / 2, UP + 0.6), STRUT + "in the shop: aspirin", color="mutedtext")
    c.label((RIGHT + W / 2, UP + 1.0), r"\mathrm{C_{9}H_{8}O_{4}}", pos="center")
    skeleton(c, molecules.structure("structures/aspirin.yaml"), (LEFT + W / 2 + 0.45, LOW + H / 2), 0.5)
    c.text((RIGHT + W / 2, LOW + 1.0), STRUT + r"\texttt{CC(=O)Oc1ccccc1C(=O)O}")
    a, b, m, n = LEFT + W + 0.12, RIGHT - 0.12, UP - 0.12, LOW + H + 0.12
    for p, q in (((a, UP + H / 2), (b, UP + H / 2)), ((a, LOW + H / 2), (b, LOW + H / 2)), ((LEFT + W / 2, m), (LEFT + W / 2, n)),
                 ((RIGHT + W / 2, m), (RIGHT + W / 2, n)), ((a, UP + 0.1), (b, LOW + H - 0.1)), ((a, LOW + H - 0.1), (b, UP + 0.1))):
        c.segment(p, q, color=COUNT, width=1.1)
        c.arrow(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), q, color=COUNT, width=1.1)
        c.arrow(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), p, color=COUNT, width=1.1)
