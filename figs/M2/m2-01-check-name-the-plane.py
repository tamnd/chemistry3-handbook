"""M2, Chapter 1, fig:cub-check-plane. A plane that cuts a at one half and c at one and runs along b."""

from _m2_01 import FULL, ONE, TWO, W, Scene, page, words
from chb.figlib import figure

PLANE = [(0.5, 0, 0), (0.5, 1, 0), (0, 1, 1), (0, 0, 1)]
assert all(2 * x + z == 1 for x, y, z in PLANE)


@figure("m2-01-check-name-the-plane", size=(FULL * 0.6, 2.2), kind="crystal",
        alt="A cube with a marked corner, 0, and its three edges a, b and c. A shaded plane goes from the middle of the edge a to the end of the edge c, and it runs along the edge b through the whole cube.")
def f(c):
    page(c, FULL * 0.6, 2.2)
    s = Scene(c, (0.3 * W, 2.8), 3.6, 28, 17)
    s.box(colour="muted")
    s.face(PLANE, ONE, 0.5, 0.65)
    for i in range(3):
        s.line((0, 0, 0), [1.0 if k == i else 0.0 for k in range(3)], "ink", 1.5)
    s.point((0, 0, 0), 0.09, TWO)
    s.paint()
    for q, t, d in (((0.78, 0, 0), "$a$", (0, -0.3)), ((0, 0.6, 0), "$b$", (-0.05, 0.3)), ((0, 0, 0.5), "$c$", (-0.3, 0)), ((0.5, 0, 0), r"$\tfrac12$", (0, -0.4)), ((0, 0, 0), "0", (-0.2, -0.36)), ((0, 0, 1), "1", (-0.32, 0))):
        words(c, *(s.on(q) + d), t, TWO if t == "0" else "ink")
