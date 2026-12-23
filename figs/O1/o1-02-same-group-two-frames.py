"""O1, Chapter 2, fig:drw-two-frames. The acid group on a frame of two carbons and on the frame of cholic acid."""

from _o1_02 import KINDS, STRUT, has, hydrogens, light, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.35
SMALL, LARGE = has(record("ethanoic-acid"), "acid"), has(record("cholic-acid"), "acid", "alcohol", "alcohol", "alcohol")


@figure("o1-02-same-group-two-frames", size=(FULL, H), aspect="auto", kind="structure",
        alt="On the left ethanoic acid, a corner with COOH. On the right cholic acid, four joined rings with three OH and a chain that ends in "
            "COOH. The same red band lies under the acid group of both.")
def same_group_two_frames(c):
    page(c, FULL, H)
    assert [len(m.atoms) + hydrogens(m) for m in (SMALL, LARGE)] == [8, 69]
    light(c, skeleton(c, SMALL, (2.1, 3.2), bond=0.72), ("acid",))
    light(c, skeleton(c, LARGE, (8.9, 3.45), bond=0.72), ("acid",))
    red = KINDS["acid"].colour
    c.text((2.1, 0.75), STRUT + "ethanoic acid, 8 atoms")
    c.text((8.9, 0.75), STRUT + "cholic acid, 69 atoms")
    c.text((2.1, 0.3), r"$K \approx 39$", color=red)
    c.text((8.9, 0.3), r"$K \approx 23$", color=red)
    assert [round(10 ** (6.35 - p)) for p in (4.76, 4.98)] == [39, 23]
