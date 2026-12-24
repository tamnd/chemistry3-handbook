"""F7, Chapter 10, fig:cmb-one-becomes-many. One cloud under the six moves of ammonia, seen from above."""

from _f7_10 import ARRIVES, DARK, HYDROGEN, MIRROR, TURN, around, beads, move, page, polar

from chb.figlib import FULL, figure

NAMES = ("E", "C_3", "C_3^2", r"\sigma_1", r"\sigma_2", r"\sigma_3")


@figure("f7-10-one-becomes-many", size=(FULL, 1.6), kind="drawing",
        alt="Six times the three hydrogen atoms of ammonia from above, with the nitrogen atom in the middle. After E the cloud is on atom 1, after C3 on atom 2, after C3 squared on atom 3, after sigma 1 on atom 1, after sigma 2 on atom 3, after sigma 3 on atom 2.")
def one(c):
    page(c, FULL, 1.6)
    assert len(HYDROGEN) == 3 and sorted(ARRIVES) == [0, 0, 1, 1, 2, 2] and move("C3") == "C_{3}"
    for k, (name, to) in enumerate(zip(NAMES, ARRIVES, strict=True)):
        at = (0.95 + 2.24 * k, 2.35)
        if k > 2:
            a = 120 * (k - 3)
            c.segment(polar(0.98, a, at), polar(0.98, a + 180, at), color=MIRROR, width=1.1, dash="dashed")
        beads(c, at, 0.75, [1 if j == to else 0 for j in range(3)], big=0.3, words=["+"] * 3, top=1)
        c.circle(at, 0.13, fill="#3B5BDB", color=DARK, width=0.7)
        for j in range(3):
            c.text(polar(1.24, 120 * j + (24 if not j else 0), at), str(j + 1), size="small", color="mutedtext")
        if k in (1, 2):
            around(c, at, 0.42, 5, 110 if k == 1 else 230, kind=TURN)
        c.label((at[0], 0.45), name, pos="center", color=MIRROR if k > 2 else TURN if k else "ink")
