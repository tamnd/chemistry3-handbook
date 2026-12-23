"""Q1, Chapter 2, fig:box-many-nodes-one-third. The middle third of the box for j = 1 and for j = 30."""

from _q1_02 import FULL, INK, SQUARE, chance, frame, page, psi, text, under

from chb.figlib import figure

H = 2.35


@figure("q1-02-many-nodes-one-third", size=(FULL, H), kind="graph",
        alt="Two graphs over the box. Left, j = 1: one wide hill, and the middle third holds 0.609 of the area. Right, j = 30: thirty narrow hills of equal height, and the middle third holds 0.333.")
def thirds(c):
    page(c, FULL, H)
    for x0, j in ((0.7, 1), (7.4, 30)):
        f = frame(c, (0, 1), (0, 2.1), (x0, 0.95, x0 + 5.2, 4.75))
        f.axes("x/L", "", "", "", xticks=(0, 1 / 3, 2 / 3, 1), xticklabels=("0", "1/3", "2/3", "1"), yticks=(0, 1, 2), over=(0.15, 0.2))
        g = lambda x: psi(j, x) ** 2
        under(c, f, g, 1 / 3, 2 / 3, k=0.6, n=600)
        f.curve(g, 0, 1, color=SQUARE, width=1.8 if j == 1 else 0.8, n=1200)
        text(c, x0 + 2.6, 5.4, rf"$j = {j}$: chance {chance(j, 1 / 3, 2 / 3):.3f}", INK)
