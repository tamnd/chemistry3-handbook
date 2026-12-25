"""M1, Chapter 11, fig:tac-free-place. The place where the chain grows: a metal atom with four neighbours that stay, the end of the chain, and one empty place. A model. Hydrogen is left out."""

from _m1_11 import CRYSTAL, GREY, UP, WRONG, ball_chain, page, words
from chb.figlib import FULL, figure


@figure("m1-11-free-place-at-a-metal", size=(FULL, 2.8), aspect="auto", kind="molecule-3d",
        alt="A violet ball in the middle with four grey balls round it. To the upper left a chain of small dark balls with blue groups. To the right a dashed ring marks the empty place.")
def free_place_at_a_metal(c):
    page(c, FULL, 2.8)
    look = {"c": ("#4B5563", 0.36), "u": (UP, 0.6), "M": (CRYSTAL, 0.8), "n": ("#9CA3AF", 0.6)}
    atoms = [("M", (0, 0, 0)), ("n", (0, 2.3, 0)), ("n", (0, -2.3, 0)), ("n", (0, 0, 2.3)), ("n", (0, 0, -2.3))]
    line = [(-2.1, 0, 0), (-2.75, 1.4, 0), (-4.25, 1.4, 0.2), (-4.9, 2.8, 0.2), (-6.4, 2.8, 0.4), (-7.05, 4.2, 0.4)]
    atoms += [("c", p) for p in line] + [("u", (-2.2, 2.3, 1.2)), ("u", (-4.4, 3.7, 1.4))]
    bonds = [(0, k) for k in range(1, 6)] + [(k, k + 1) for k in range(5, 10)] + [(6, 11), (8, 12)]
    ball_chain(c, atoms, bonds, (6.8, 2.75), turn=22, tilt=-28, scale=0.62, look=look)
    x, y = 8.15, 2.75
    c.circle((x, y), 0.45, color=WRONG, width=1.4, dash="dashed")
    words(c, 8.85, 2.75, "the empty place", pos="right", colour=WRONG)
    words(c, 7.35, 1.95, "metal", pos="right", colour=CRYSTAL)
    words(c, 8.2, 4.6, "four neighbours that stay", pos="right", colour=GREY)
    words(c, 0.2, 5.9, "the chain", pos="right", colour=UP)
    words(c, 0.2, 0.45, "a model, not measured", pos="right", colour=GREY)
