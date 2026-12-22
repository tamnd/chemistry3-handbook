"""F4, Chapter 6, fig:dep-ladder. The open form of D-glucose with wedges and as the ladder of Fischer."""

from _f4_06 import cross, ladder, page

from chb.figlib import FULL, figure, molecules

CHAIN = (2, 3, 5, 7, 9, 11)


@figure("f4-06-glucose-as-ladder", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="The open form of D-glucose, C6H12O6. At the left the skeleton with four wedges. At the right the cross with four "
            "rungs, numbered 2 to 5 from above: OH right, left, right, right, with CHO above and CH2OH below.")
def glucose_as_ladder(c):
    page(c, FULL, 2.45, low=0.0)
    path = "structures/glucose-open.yaml"
    way = ladder(path, CHAIN)
    assert way == ["right", "left", "right", "right"]
    molecules.skeletal(c, molecules.structure(path), at=(5.65, 3.3), bond=0.85)
    p = cross(c, (9.6, 4.75), [("H", "OH") if w == "right" else ("OH", "H") for w in way], "CHO", "CH2OH", arm=0.85, step=0.88,
              numbers=(2, 3, 4, 5))
    for q, w in zip(p, way):
        c.text((11.75, q[1]), w, color="accent")
