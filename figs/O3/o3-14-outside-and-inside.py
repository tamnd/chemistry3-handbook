"""O3, Chapter 14: outside and inside."""

from _o3_14 import places
from _o3_14_draw import FULL, page, cage, ENDO, EXO, OUT, words, figure


@figure("o3-14-outside-and-inside", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two drawings of the same cage of seven carbon atoms with numbers. Left, the group X on C2 points up and out, on "
            "the side of the handle C7. Right, X points down under the cage, on the side of C6.")
def outside_and_inside(c):
    page(c, FULL, 2.6)
    P = places("norbornane")
    for x, h, name, say in ((3.3, EXO, r"\textit{exo}", "X beside the handle"), (9.9, ENDO, r"\textit{endo}", "X under the cage")):
        cage(c, P, (x, 3.45), 1.05, guests=[(1, h, "X", OUT)], bold=[(0, 5)], nudge={1: (0.02, -0.3)})
        words(c, x, 6.2, name)
        words(c, x, 0.4, say, "mutedtext")
