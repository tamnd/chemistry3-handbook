"""O2, Chapter 3, fig:imi-gives-at-carbon. Two drawings of the enamine of acetone and morpholine."""

from _o2_03 import FULL, RICH, figure, frame, mark, page, sign, step, words

way = step("enamine-two-drawings")
H = 2.0


@figure("o2-03-enamine-gives-at-carbon", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two drawings of one enamine with an arrow with two heads between them. Left: a lone pair on nitrogen and a double bond between two carbon "
            "atoms, with two curved arrows. Right: a double bond to nitrogen, which has a plus sign, and a lone pair with a minus sign on the outer "
            "carbon atom, which has a red spot.")
def gives(c):
    page(c, FULL, H)
    frame(c, way, 1, 0.6, 2.7, bond=0.9)
    sign(c, 6.6, 2.5, "<->", 0.95)
    _, at = frame(c, way, 2, 8.1, 2.7, bond=0.9, arrows=False, pairs=(1, 8), h={1: "left"})
    mark(c, at(1), RICH, 0.32)
    words(c, at(1)[0] + 0.7, at(1)[1], "here it gives", RICH, "right")
