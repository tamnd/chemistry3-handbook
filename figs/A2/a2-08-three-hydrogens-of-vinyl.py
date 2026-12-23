"""A2, Chapter 8, fig:cpl-vinyl-three. The three hydrogens at the end of linalool and the steps between them."""

from _a2_08 import BIG, FULL, GREY, PROTON, SMALL, STRUT, figure, page


@figure("a2-08-three-hydrogens-of-vinyl", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="A double bond between two carbon atoms. The left one carries the rest of the molecule and the hydrogen X. The right one carries two hydrogens. Arrows "
            "with two heads give the steps: 10.8 Hz between X and the hydrogen on its own side, 17.4 Hz to the one on the other side, 1.2 Hz between those two.")
def vinyl(c):
    page(c, FULL, 2.45)
    a, b = (5.4, 2.7), (8.1, 2.7)
    x, same, other, rest = (4.3, 4.6), (9.2, 4.6), (9.2, 0.8), (4.3, 0.8)
    c.segment((a[0], 2.8), (b[0], 2.8), color="ink", width=1.6)
    c.segment((a[0], 2.6), (b[0], 2.6), color="ink", width=1.6)
    for p, q in ((a, x), (a, rest), (b, same), (b, other)):
        c.segment(p, q, color="ink", width=1.6)
    c.text((3.9, 0.55), STRUT + "the rest", color=GREY, pos="left", gap=0)
    c.circle((x[0] - 0.12, x[1] + 0.2), 0.33, color=PROTON, fill="white", width=2.2)
    c.text((x[0] - 0.12, x[1] + 0.2), STRUT + "X", color=PROTON)
    for p in (same, other):
        c.circle((p[0] + 0.12, p[1] + (0.2 if p is same else -0.1)), 0.3, color="ink", fill="white", width=1.0)
        c.text((p[0] + 0.12, p[1] + (0.2 if p is same else -0.1)), STRUT + "H")
    c.arrow((4.65, 4.95), (8.85, 4.95), color=SMALL, width=1.4, both=True)
    c.text((6.75, 4.95), STRUT + "10.8 Hz", color=SMALL, pos="above", gap=2)
    c.arrow((4.45, 4.45), (8.98, 0.95), color=BIG, width=1.4, both=True, dash="dashed")
    c.text((5.95, 3.75), STRUT + "17.4 Hz", color=BIG, pos="right", gap=0)
    c.arrow((9.5, 4.4), (9.5, 1.1), color=GREY, width=1.4, both=True)
    c.text((9.7, 2.75), STRUT + "1.2 Hz", color=GREY, pos="right", gap=0)
