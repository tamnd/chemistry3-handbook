"""A1, Chapter 8, fig:rdx-lab-view. Five pictures of the bottle, for water with much oxygen and with little. The colours are about real."""

from _a1_08 import BLUE, CREAM, IODINE, RUST, STRAW, STRUT, W, bottle, flakes, flask, lines, page

from chb.figlib import FULL, figure

COLOURS = "real"
H = 3.5
HEADS = ("flakes form", "they sink", "with the acid", "with starch", "the end")


@figure("a1-08-lab-supervised-view", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows of five pictures. Upper row, much oxygen: brown flakes, brown flakes on the ground, a clear brown liquid, a dark blue flask, a clear flask. "
            "Lower row, little oxygen: cream flakes, cream flakes on the ground, a pale yellow liquid, a paler blue flask, a clear flask.")
def view(c):
    page(c, FULL, H)
    left = 1.75
    for k, head in enumerate(HEADS):
        x = left + (W - left) / 10 * (2 * k + 1)
        c.text((x, 8.5), STRUT + head)
        for y, solid, edge, water, free, blue in ((4.65, RUST, "#3E240F", "#EAE3D8", IODINE, BLUE), (0.55, CREAM, "#A8987A", "#F3F1EA", STRAW, "#5E6A9E")):
            if k < 2:
                bottle(c, x, y, 1.75, water)
                flakes(c, x, y, 1.75, solid, edge, n=120 if k == 0 else 170, seed=7 + k, size=0.05, high=1.05 if k == 0 else 0.42, sunk=0.05 if k == 0 else 0.35)
            elif k == 2:
                bottle(c, x, y, 1.75, free)
            else:
                flask(c, x, y, 1.42, 0.6, blue if k == 3 else "#EDF4F7")
    lines(c, 0.85, 6.0, ("much", "oxygen"))
    lines(c, 0.85, 1.9, ("little", "oxygen"))
    c.segment((0.1, 4.3), (W - 0.1, 4.3), color="light", width=0.8)
