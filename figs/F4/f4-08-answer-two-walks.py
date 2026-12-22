"""F4, Chapter 8, fig:chn-answer-walks. The proof of the two walks: the longest chain A to B, the start S and the far end D."""

from _f4_chain import CHAIN, COUNT, SIDE, page

from chb.figlib import FULL, figure

A, X, B = (1.0, 3.3), (6.3, 3.3), (11.8, 3.3)
F, S, D = (6.3, 2.1), (4.3, 0.9), (8.7, 0.75)


@figure("f4-08-answer-two-walks", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A long level line from the end A to the end B with the point X on it. From X a short line goes down to the fork F. From F one line goes to "
            "the start S on the left and one to the far end D on the right.")
def answer_two_walks(c):
    page(c, FULL, 1.75)
    c.path([A, B], color=CHAIN, width=2.6)
    for p, q, colour in ((X, F, "ink"), (F, S, "ink"), (F, D, COUNT)):
        c.path([p, q], color=colour, width=1.8)
    for p, name, pos, colour in ((A, "A", "left", CHAIN), (B, "B", "right", CHAIN), (X, "X", "above", "ink"), (F, "F", "left", "ink"),
                                 (S, "S", "left", SIDE), (D, "D", "right", COUNT)):
        c.circle(p, 0.12, n=30, fill=colour, color="white", width=0.8)
        dx, dy = {"left": (-0.35, 0), "right": (0.35, 0), "above": (0, 0.4)}[pos]
        c.text((p[0] + dx, p[1] + dy), rf"\strut {name}", color=colour)
    c.text((3.4, 3.75), r"\strut the longest chain", color=CHAIN)
    c.text((2.0, 0.9), r"\strut the start", color=SIDE)
    c.text((9.4, 0.75), r"\strut the end of the first walk", pos="right", gap=0, color=COUNT)
