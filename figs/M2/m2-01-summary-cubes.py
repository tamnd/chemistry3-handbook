"""M2, Chapter 1, fig:cub-summary. The way of the chapter: lattice, basis, cell, content, density."""

from _m2_01 import FULL, GREY, W, Scene, ball, box, mark, page, panel, salt_sites, words
from chb.figlib import figure

HEADS = ("lattice", "basis", "cell", "content", "density")


@figure("m2-01-summary-cubes", size=(FULL, 1.85), kind="drawing",
        alt="Five pictures in a row with arrows between them: a net of points, a pair of ions, the cube of salt, the words 4 NaCl, and a balance with 2.16 grams per cubic centimetre.")
def f(c):
    page(c, FULL, 1.85)
    w = (W - 0.1) / 5
    x = [0.05 + w * (k + 0.5) for k in range(5)]
    for k, t in enumerate(HEADS):
        panel(c, x[k] - w / 2 + 0.2, 0.95, x[k] + w / 2 - 0.2, 3.85, k=0.95)
        words(c, x[k], 4.2, r"\textbf{" + t + "}")
        if k:
            c.arrow((x[k] - w / 2 - 0.19, 2.4), (x[k] - w / 2 + 0.19, 2.4), color="ink", width=1.4)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if (i + j) % 2 == 0:
                mark(c, (x[0] + 0.42 * i, 2.4 + 0.5 * j), 0.07)
    ball(c, (x[1] - 0.32, 2.4), "Cl", 0.4, -1)
    ball(c, (x[1] + 0.52, 2.4), "Na", 0.31, 1)
    s = Scene(c, (x[2], 2.4), 1.4, 22, 14)
    s.box()
    for p, e, _ in salt_sites():
        s.ball(p, e, 0.065 if e == "Na" else 0.095, show="none")
    s.paint()
    c.label((x[3], 2.65), r"Z_\mathrm{f} = 4", pos="center")
    words(c, x[3], 2.05, "4 NaCl")
    box(c, x[4], 2.75, 1.7, 0.75, "2.16")
    c.polygon([(x[4] - 0.8, 1.45), (x[4] + 0.8, 1.45), (x[4] + 0.6, 1.85), (x[4] - 0.6, 1.85)], fill="#9CA3AF", color="ink", width=0.8)
    c.segment((x[4], 1.85), (x[4], 2.37), color="ink", width=1.2)
    for k, t in enumerate(("where?", "what?", "which box?", "how much?", "is it true?")):
        words(c, x[k], 0.45, t, GREY)
