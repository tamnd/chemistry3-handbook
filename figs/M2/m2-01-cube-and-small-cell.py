"""M2, Chapter 1, fig:cub-small-cell. The primitive cell of salt inside the cube, and the same cell alone. The moving figure has the same name."""

import numpy as np
from _m2_01 import A, FULL, GREY, ONE, W, Scene, page, panels, salt_sites, words
from chb.figlib import figure

STEPS = np.array([(0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)])
P = A / np.sqrt(2)
assert abs(abs(np.linalg.det(STEPS)) - 0.25) < 1e-12 and round(P, 1) == 398.8
assert all(abs(STEPS[i] @ STEPS[j] / 0.5 - 0.5) < 1e-12 for i, j in ((0, 1), (0, 2), (1, 2)))          # 60 degrees


def small(s):
    """The walls of the small box, half clear, and its edges."""
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        for o in (np.zeros(3), STEPS[k]):
            s.face([o, o + STEPS[i], o + STEPS[i] + STEPS[j], o + STEPS[j]], ONE, 0.72, 0.4)
    s.box(steps=STEPS, colour=ONE, width=1.8)


@figure("m2-01-cube-and-small-cell", size=(FULL, 2.95), kind="crystal",
        alt="Left: the cube of salt with a slanted box inside it. The box begins at a corner of the cube and its edges end in the middle of three faces. Right: the slanted box alone, larger, with chloride ions on its eight corners and one sodium ion inside, edges of 399 pm and an angle of 60 degrees.")
def f(c):
    page(c, FULL, 2.95)
    x = panels(c, (0.05, 7.4, W - 0.05), 0.1, 6.85, ("the cube: 4 pairs", "a primitive cell: 1 pair"))
    s = Scene(c, (x[0], 3.85), 4.0, 24, 16)
    s.box()
    small(s)
    for p, e, _ in salt_sites():
        s.ball(p, e, 0.042 if e == "Na" else 0.062, show="none")
    s.paint()
    words(c, x[0], 0.45, f"edge {A:.0f} pm", GREY)
    s = Scene(c, (x[1], 3.8), 4.0, 24, 16, middle=STEPS.sum(axis=0) / 2)
    small(s)
    for i in range(8):
        s.ball(sum((STEPS[k] * (i >> k & 1) for k in range(3)), np.zeros(3)), "Cl", 0.062, show="none")
    s.ball((0.5, 0.5, 0.5), "Na", 0.042, show="none")
    s.paint()
    words(c, x[1], 0.45, f"edges {P:.0f} pm, angles 60°", GREY)
