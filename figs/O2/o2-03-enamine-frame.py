"""O2, Chapter 3, fig:imi-enamine-frames. A base takes the proton from the neighbour carbon atom, and the enamine is there."""

from _o2_03 import FULL, IN, figure, frame, page, sign, step, words

way = step("iminium-of-acetone-and-morpholine-loses-a-proton")
H = 2.1


@figure("o2-03-enamine-frame", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: the iminium ion of acetone and morpholine beside a water molecule. An arrow goes from a lone pair of water to a hydrogen atom of a "
            "CH3 group, one from the bond C-H into the bond between the two carbon atoms, and one from the bond C=N to nitrogen. Right: the enamine, "
            "with a double bond between two carbon atoms and a lone pair on nitrogen, and H3O plus.")
def enamine(c):
    page(c, FULL, H)
    frame(c, way, 1, 0.3, 2.85, bond=0.8)
    sign(c, 6.95, 2.6, "<=>", 0.85)
    frame(c, way, 2, 8.0, 2.85, bond=0.8)
    words(c, 3.3, 0.35, "iminium ion", "accent")
    words(c, 10.6, 0.35, "enamine", IN)
