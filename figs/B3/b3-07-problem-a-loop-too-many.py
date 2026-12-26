"""B3, Chapter 7, fig:rnp-problem-loops. A gene on its message with three loops on the side of the gene and one on the side of the message. Invented for this page."""

from _b3 import DNA, RNA, note, page
from _b3_01 import words
from _b3_07 import arc
from chb.figlib import FULL, figure


@figure("b3-07-problem-a-loop-too-many", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A gene and a message run side by side and are joined by short bars in five places. Between them the gene stands out in three loops above. Below, the message stands out in one small loop.")
def problem_a_loop_too_many(c):
    page(c, FULL, 2.35)
    y, g = 2.5, 0.34
    gene, mess = [(0.7, y + 1.0)], [(1.1, y)]
    spots = [("p", 1.4, 3.0), ("g", 3.0, 3.35, 1.0), ("p", 3.35, 5.0), ("m", 5.0, 5.3, 0.75), ("p", 5.3, 7.1), ("g", 7.1, 7.5, 2.3), ("p", 7.5, 9.2), ("g", 9.2, 9.5, 0.8), ("p", 9.5, 11.6)]
    n = {"g": 0, "m": 0}
    for kind, a, b, *high in spots:
        if kind == "p":
            gene += [(a, y + g), (b, y + g)]
            mess += [(a, y), (b, y)]
            for k in range(int((b - a) / 0.2)):
                u = a + 0.1 + 0.2 * k
                c.segment((u, y), (u, y + g), color="#A5AFC9", width=1.0)
        elif kind == "g":
            n["g"] += 1
            gene += arc(a, b, y + g, high[0])
        else:
            n["m"] += 1
            mess += [(u, 2 * y - v) for u, v in arc(a, b, y, high[0])]
    if n != {"g": 3, "m": 1}:
        raise ValueError("three loops of the gene and one of the message")
    c.path([*gene, (12.4, y + 1.0)], color=DNA, width=2.2)
    c.path([*mess, (11.9, y)], color=RNA, width=2.2)
    words(c, 0.2, y + 1.35, "the gene", "right", DNA)
    words(c, 0.2, y - 0.45, "the message", "right", RNA)
    for u, t in ((3.55, "a"), (5.55, "b"), (7.85, "c"), (9.85, "d")):
        words(c, u, y - 0.75 if t == "b" else y + 1.1, t)
    note(c, 13.2, 0.4)
