"""B2, Chapter 4, fig:nad-clusters. The clusters 2Fe-2S and 4Fe-4S."""

from _b2_04 import GREY, IRON, SULFUR, ball, cubane, page, say
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-04-cluster-shapes", size=(FULL, H), kind="molecule-3d",
        alt="Left, a flat rhomb of two orange iron atoms and two yellow sulfur atoms. Each iron atom has two more sulfur atoms outside, which belong "
            "to cysteines. Right, a cube: at its eight corners iron and sulfur take turns, and each of the four iron atoms has one more sulfur atom "
            "outside.")
def draw(c):
    page(c, FULL, H)
    x, y = 3.35, 3.75
    fe = [(x - 0.8, y), (x + 0.8, y)]
    s2 = [(x, y + 0.75), (x, y - 0.75)]
    outer = [(x - 1.75, y + 0.95), (x - 1.75, y - 0.95), (x + 1.75, y + 0.95), (x + 1.75, y - 0.95)]
    for f in fe:
        for q in s2:
            c.segment(f, q, color=GREY, width=1.6)
    for k, q in enumerate(outer):
        c.segment(fe[k // 2], q, color=GREY, width=1.6)
        d = -1 if k < 2 else 1
        c.path([q, (q[0] + 0.45 * d, q[1] + 0.25), (q[0] + 0.85 * d, q[1])], color="light", width=1.4)
        ball(c, *q, SULFUR, 0.26)
    for q in s2:
        ball(c, *q, SULFUR, 0.32)
    for q in fe:
        ball(c, *q, IRON, 0.32)
    cubane(c, 9.9, 3.75, 1.75, 0.31)
    say(c, x, 0.95, r"2Fe$-$2S")
    say(c, 9.9, 0.95, r"4Fe$-$4S")
    for u, ink, words in ((0.6, IRON, "iron"), (2.4, SULFUR, "sulfide"), (4.7, SULFUR, "sulfur of a cysteine")):
        ball(c, u, 6.65, ink, 0.2 if words != "sulfur of a cysteine" else 0.16)
        say(c, u + 0.35, 6.65, words, "right")
