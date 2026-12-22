"""F2, Chapter 4, fig:wei-in-and-out. A flask that is right for what is in it, and a pipette that is right for what runs out."""

from _f2_04 import PUSH, WATER, tint
from _f2_04_pipette import glass, pipette

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f2-04-in-and-out", size=(FULL, 2.75), panels=2, cols=2, kind="apparatus",
        alt="A: a flask filled to its ring, marked In, and the same flask poured out, with a thin film of water left on its wall. B: a pipette filled to "
            "its ring, marked Ex, and the same pipette after the water has run out, with a film on its wall and a little water in its tip.")
def in_and_out(a, b):
    a.view(-6, 19.5, -2.6, 22)
    p = ch.glass.volumetric_flask(a, (0, 0), 100, 100, WATER)
    ch.glass.volumetric_flask(a, (12, 0), 100, 0, WATER)
    a.text((0, 2.6), "In", gap=0)
    a.text((12, 2.6), "In", gap=0)
    wall = [(r - 0.17, z) for r, z in p.outline if 0.3 < z < p.level]
    for s in (-1, 1):
        a.path([(12 + s * r, z) for r, z in wall], color=tint(WATER, 0.25), width=1.6)
    a.path([(3.6, 11), (8.4, 11)], width=1.0, arrow="->")
    a.text((6, 11), "poured out", pos="above", gap=3)
    a.path([(17.2, 3.4), (15.2, 3.4)], color=PUSH, width=1.0, arrow="->")
    a.text((17.3, 3.4), "film", pos="right", color=PUSH, gap=2)
    a.caption = "to contain: the ring counts what is in"
    b.view(-6, 18, -2.6, 28)
    pipette(b, (0, 1), level=18.5, mark=18.5)
    pipette(b, (12, 1), level=0.9, mark=18.5, film=True)
    b.text((-1.4, 12), "Ex", pos="left", gap=0)
    b.text((13.3, 12), "Ex", pos="right", gap=0)
    glass(b, 12, -2.3, 7.4, 5.6, 1.9)
    b.path([(2.4, 15), (9.4, 15)], width=1.0, arrow="->")
    b.text((5.9, 15), "let out", pos="above", gap=3)
    b.caption = "to deliver: the ring counts what comes out"
