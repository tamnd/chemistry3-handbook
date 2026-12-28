"""B3, Chapter 11, fig:gtl-pig-ox-human. The letters of the two chains of human insulin (data/B3/insulin-protein), the three bridges, and the letters that differ in pigs and cattle. The moving figure is interactive/turn-insulin."""

from _b3 import PROTEIN, SULFUR, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

A, B = "GIVEQCCTSICSLYQLENYCN", "FVNQHLCGSHLVEALYLVCGERGFFYTPKT"
PIG, OX = "#BE123C", "#7C3AED"
W = 0.425
assert (len(A), len(B)) == (21, 30)
assert [k + 1 for k, t in enumerate(A) if t == "C"] == [6, 7, 11, 20] and [k + 1 for k, t in enumerate(B) if t == "C"] == [7, 19]


@figure("b3-11-pig-ox-human", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Two chains of letters, A with 21 and B with 30 amino acids. Bridges of sulfur run from A6 to A11, from A7 to B7 and from A20 to B19. Letters that differ: B30 is T in people and A in pigs and cattle. A8 is T in people and A in cattle, A10 is I in people and V in cattle.")
def three(c):
    page(c, FULL, 2.45)
    ya, yb = 3.85, 1.75
    def xa(n):
        return 0.78 + (n - 1) * W
    xb = xa
    for y, text in ((ya, A), (yb, B)):
        c.segment((xa(1), y), (xa(len(text)), y), color=PROTEIN, width=1.0)
        for k, t in enumerate(text):
            odd = (text is A and k + 1 in (8, 10)) or (text is B and k + 1 == 30)
            c.circle((xa(k + 1), y), 0.2, fill="#FFFFFF" if odd else tint(SULFUR if t == "C" else PROTEIN, 0.55 if t == "C" else 0.85), color="ink" if odd else SULFUR if t == "C" else PROTEIN, width=1.4 if odd else 0.8)
            words(c, xa(k + 1), y, t)
    for p, q in (((xa(7), ya - 0.2), (xb(7), yb + 0.2)), ((xa(20), ya - 0.2), (xb(19), yb + 0.2))):
        c.segment(p, q, color=SULFUR, width=2.2)
    c.path([(xa(6), ya + 0.2), (xa(6), ya + 0.62), (xa(11), ya + 0.62), (xa(11), ya + 0.2)], color=SULFUR, width=2.2)
    words(c, 0.1, ya, "A", "right")
    words(c, 0.1, yb, "B", "right")
    for n, t in ((8, "A"), (10, "V")):
        c.segment((xa(n), ya - 0.2), (xa(n), ya - 0.5), color=OX, width=0.8)
        words(c, xa(n), ya - 0.72, t, colour=OX)
    words(c, xa(10) + 0.4, ya - 0.72, "cattle", "right", OX)
    c.segment((xb(30), yb + 0.2), (xb(30), yb + 0.5), color=PIG, width=0.8)
    words(c, xb(30), yb + 0.72, "A", colour=PIG)
    words(c, xb(30) + 0.2, yb + 1.15, "pigs and cattle", "left", PIG)
    for n in (1, 5, 10, 15, 20, 25, 30):
        if n < 21 and n not in (10,):
            words(c, xa(n), ya + 0.42 if n not in (6, 10) else ya + 0.85, str(n), colour="mutedtext")
        words(c, xb(n), yb - 0.45, str(n), colour="mutedtext")
    words(c, 0.6, 0.55, "a ring round the letter: here pigs or cattle have another one", "right", "mutedtext")
    c.segment((xa(15) + 1.2, 5.6), (xa(15) + 1.8, 5.6), color=SULFUR, width=2.2)
    words(c, xa(15) + 2.0, 5.6, "bridge of two sulfur atoms", "right")
