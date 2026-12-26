"""O2, Chapter 14, fig:ser-coat. One link by plan, with two coats and a good leaving group."""

from _o2_14 import CENTRE, IN, OUT, chain, coat, goes, link, mark, move, page, words

from chb.figlib import FULL, figure

H = 3.45


@figure("o2-14-coat-activate-join", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three lines from top to bottom. First line: a unit with a box coat A on its nitrogen atom and X at its C=O, and a second unit with a free NH2 group and a box coat B at its "
            "acid end. The carbon atom of the C=O with X is teal, the free NH2 is blue and X is brown. An arrow with the moves A and L leads down, and X leaves. Second line: both units in "
            "one chain with a marked link between them, coat A on the left and coat B on the right. Third line: the same chain without coat A, with a free NH2 group.")
def plan(c):
    page(c, FULL, H)
    b = 0.72
    _, at = chain(c, "R", 1.75, 7.35, b, left="tie", right="X", anchor=1, colours={21: OUT})
    coat(c, at(1), -1, "A")
    mark(c, at(13), CENTRE, k=0.6)
    _, bt = chain(c, "R", 7.35, 7.35, b, left="NH2", right="tie", anchor=11, high=False, colours={11: IN})
    coat(c, bt(21), 1, "B")
    words(c, 6.0, 7.35, "+")
    goes(c, (3.9, 6.2), (3.9, 5.45), width=1.1)
    move(c, "A", 4.45, 5.85, 0.22)
    move(c, "L", 5.0, 5.85, 0.22)
    words(c, 5.45, 5.85, "X goes", OUT, "right")
    _, at = chain(c, "RR", 1.75, 4.2, b, left="tie", right="tie", anchor=1)
    link(c, at, 1, r=0.27)
    coat(c, at(1), -1, "A")
    coat(c, at(31), 1, "B")
    words(c, 8.3, 4.2, "one link, and only one way", "accent", "right")
    goes(c, (3.9, 2.95), (3.9, 2.2), width=1.1)
    words(c, 4.2, 2.6, "coat A off", pos="right")
    _, at = chain(c, "RR", 1.75 + b * 0.866, 1.2, b, left="NH2", right="tie", anchor=11, high=True, colours={11: IN})
    link(c, at, 1, r=0.27)
    coat(c, at(31), 1, "B")
    words(c, 8.3, 1.2, "ready for the next unit", IN, "right")
