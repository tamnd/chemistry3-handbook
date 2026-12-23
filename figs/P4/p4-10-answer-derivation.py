"""P4, Chapter 10, fig:whl-answer-derivation. The carrier R at a fork, and the two atoms that bring it back."""

from _p4_10 import BACK, FORMED, FORWARD, FULL, HIDDEN, page, pill, way

from chb.figlib import figure


@figure("p4-10-answer-derivation", size=(FULL, 2.75), kind="mechanism",
        alt="The carrier R stands on the left. An upper way with X2 gives the product RX and the atom X. A lower way with Y2 gives RY and the atom Y. "
            "Both atoms take a hydrogen atom from RH and give R again.")
def fork(c):
    page(c, FULL, 2.75)
    m = 3.5
    pill(c, 1.0, m, "\\mathrm{R}", HIDDEN, 0.55, 0.42, math=True)
    for s, a, k, colour in ((1, "X", "k_x", FORWARD), (-1, "Y", "k_y", BACK)):
        y = m + 1.55 * s
        way(c, (1.65, m + 0.3 * s), (4.3, y), color=colour, width=1.8)
        c.label((2.3, m + 1.35 * s), f"{k},\\ \\mathrm{{{a}_2}}", pos="center", color=colour)
        pill(c, 5.3, y, f"\\mathrm{{R{a}}}", FORMED, 0.8, 0.42, math=True)
        c.label((6.55, y), "+", pos="center")
        pill(c, 7.6, y, f"\\mathrm{{{a}}}", HIDDEN, 0.55, 0.42, math=True)
        way(c, (8.3, y), (11.2, m + 0.3 * s), color=colour, width=1.8)
        c.label((10.4, m + 1.35 * s), "\\text{with RH}", pos="center", color=colour)
        c.text((5.3, y + 0.85 * s), "product", pos="center", color=FORMED)
    pill(c, 11.95, m, "\\mathrm{R}", HIDDEN, 0.55, 0.42, math=True)
    c.text((6.45, m), "the carrier comes back on both ways", pos="center", color="muted")
