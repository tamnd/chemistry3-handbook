"""S1, Chapter 8, fig:bnd-squash-and-let-go. Four things: before, squashed, let go."""

from _s1 import Art, box, page
from _s1_08 import squash

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-08-squash-and-let-go", size=(FULL, 3.5), kind="drawing",
        alt="Three rows with four things: a sponge, a soft ball, a sheet of paper and a ball of clay. Row one, before. Row two, two hands squash each thing. Row three, let go: the sponge and the soft "
            "ball are as before, the paper is a ball, and the clay keeps the marks of the hands.")
def let_go(c):
    page(c, FULL, 3.5)
    for state, words in enumerate(("before", "squash", "let go")):
        y = 0.05 + 2.96 * (2 - state)
        a = Art(c)
        a.shape(box(0.05, y, 13.41, y + 2.8, 0.25), ("#FFF6E3", "#FBE6D8", "#E6F1E4")[state], "#C9B99C", 1.0)
        a.word((1.4, y + 1.35), words)
        for k in range(4):
            squash(Art(c, (4.0 + 2.74 * k, y + 0.42), 1.06), k, state)
