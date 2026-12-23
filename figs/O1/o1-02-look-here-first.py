"""O1, Chapter 2, fig:drw-look-here. The way of the eyes over a skeleton of thirty atoms, in five looks."""

from _o1_02 import GREY, has, hydrogens, light, number, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.6
ION = has(record("naproxen-anion"), "salt", "ether")
INKS = ("#BE123C", "#B45309", "#0F6868", "#1D4ED8", "#475569")


@figure("o1-02-look-here-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A skeleton with two joined rings of six. At the left end is a group COO minus on a corner with a wedge, and at the right end "
            "an O with one more corner. Five numbers with arrows show the order of the looks: the groups, the minus, the rings, the corner "
            "with the wedge, and the length of the whole molecule.")
def look_here_first(c):
    page(c, FULL, H)
    assert len(ION.atoms) + hydrogens(ION) == 30
    d = light(c, skeleton(c, ION, (7.0, 3.3), bond=1.12))
    a = d.atom
    x0, x1 = d.box[0], d.box[2]
    words = {1: "groups", 2: "charges", 3: "frame", 4: "hands", 5: "size"}
    spots = {1: (0.9, 2.6), 2: (0.9, 5.4), 3: (8.2, 5.95), 4: (4.6, 5.95), 5: (6.5, 0.45)}
    for k, (x, y) in spots.items():
        number(c, (x, y), k, INKS[k - 1], 0.23)
        c.text((x + 0.33, y), rf"\strut {words[k]}", pos="right", color=INKS[k - 1], gap=0)
    # from the words to the places
    c.arrow((2.35, 2.65), a(13) + (-0.05, -0.62), color=INKS[0], width=0.9)
    number(c, (x1 + 1.0, a(2)[1]), 1, INKS[0], 0.23)
    c.arrow((x1 + 0.72, a(2)[1]), a(2) + (0.35, 0.0), color=INKS[0], width=0.9)
    c.arrow((2.55, 5.2), a(13) + (-0.12, 0.42), color=INKS[1], width=0.9)
    c.arrow((8.55, 5.65), (a(5) + a(6)) / 2 + (0.25, 0.75), color=INKS[2], width=0.9)
    c.arrow((5.2, 5.65), a(9) + (0.1, 0.18), color=INKS[3], width=0.9)
    c.arrow((x0, 0.95), (x1, 0.95), color=GREY, width=0.9, both=True)
