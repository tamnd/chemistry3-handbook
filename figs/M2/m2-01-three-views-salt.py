"""M2, Chapter 1, fig:cub-three-views. Salt as a grain, as the ions of one cell, and as a formula with the edge of its cell."""

from _m2_01 import A, FULL, GREY, W, Scene, body, page, panels, salt_grain, salt_sites, words
from chb.figlib import figure


@figure("m2-01-three-views-salt", size=(FULL, 2.2), kind="three-views",
        alt="Three panels. Left: a grain of salt, a box with worn corners. Middle: a cube with 14 larger chloride balls on corners and faces and 13 smaller sodium balls on edges and in the centre. Right: the formula NaCl, the edge a = 564.01 pm and the number of formula units, 4.")
def f(c):
    page(c, FULL, 2.2)
    x = panels(c, (0.05, 4.3, 9.2, W - 0.05), 0.1, 4.95, ("what the lens shows", "what sits in a cell", "what we write"))
    body(c, (x[0], 2.85), salt_grain(1.05, 1.0, 1.0, 0.07), 1.75, 28, 34, colour="#EEF2F7")
    c.arrow((x[0] - 1.1, 1.05), (x[0] + 1.1, 1.05), both=True, color="muted", width=0.8)
    words(c, x[0], 0.55, "0.30 mm", GREY)
    s = Scene(c, (x[1], 2.75), 2.55, 20, 13)
    s.box()
    for p, e, q in salt_sites():
        s.ball(p, e, 0.075 if e == "Na" else 0.105, show="mark" if e == "Na" else "none")
    s.paint()
    c.arrow(s.on((0, 0, 0)) + (0, -0.45), s.on((1, 0, 0)) + (0, -0.45), both=True, color="muted", width=0.8)
    words(c, x[1] - 0.5, 0.5, f"{A:.0f} pm", GREY)
    c.label((x[2], 3.95), r"\mathrm{NaCl}", pos="center", size="large")
    c.label((x[2], 2.95), rf"a = {A}\ \mathrm{{pm}}", pos="center")
    c.label((x[2], 2.15), r"\alpha = \beta = \gamma = 90^\circ", pos="center")
    c.label((x[2], 1.35), r"Z_\mathrm{f} = 4", pos="center")
