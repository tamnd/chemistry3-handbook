"""F4, Chapter 13, fig:wor-row. Row 39 of the milestone: the drawing is given, and the other three fields come from it."""

from _f4_skel import skeleton
from _f4_world import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"


@figure("f4-13-milestone-row", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="In the middle, on a dark field, the skeletal formula of vanillin: a benzene ring with CHO, OCH3 and OH. Arrows go to three "
            "fields. Formula: C8H8O3. Name: 4-hydroxy-3-methoxybenzaldehyde. Line: O=Cc1ccc(O)c(OC)c1. Below, the key "
            "MWOOGOJBHIARFG-UHFFFAOYSA-N as the judge.")
def milestone_row(c):
    page(c, FULL, 2.3)
    c.fixed = 1.0
    c.rounded_rect(0.1, 1.25, 4.6, 5.7, 0.14, fill=tint(COUNT, 0.86), color=COUNT, width=1.4)
    c.text((2.35, 5.35), STRUT + r"\textbf{39}  given: the drawing", color=COUNT)
    skeleton(c, molecules.structure("structures/vanillin.yaml"), (2.35, 3.2), 0.85)
    rows = (("formula", r"\mathrm{C_{8}H_{8}O_{3}}", True), ("name", r"4-hydroxy-3-methoxybenzaldehyde", False), ("line", r"\texttt{O=Cc1ccc(O)c(OC)c1}", False))
    for k, (head, words, math) in enumerate(rows):
        y = 4.55 - 1.5 * k
        c.arrow((4.7, y + 0.5), (5.45, y + 0.5), color=MARK, width=1.2)
        c.rounded_rect(5.55, y, 13.3, y + 1.15, 0.1, fill="white", color=MARK, width=0.9)
        c.text((5.75, y + 0.575), STRUT + head, pos="right", gap=0, color=MARK)
        c.label((7.35, y + 0.575), words if math else STRUT + words, pos="right", gap=0, math=math, box=(5.6, 0.4))
    c.text((0.3, 0.55), STRUT + "the judge", pos="right", gap=0, color="mutedtext")
    c.text((2.35, 0.55), STRUT + "MWOOGOJBHIARFG-UHFFFAOYSA-N", pos="right", gap=0, color=MARK)
