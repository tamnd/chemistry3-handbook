"""P6, Chapter 5, fig:stp-counting-turns. The still picture of the moving figure: three molecules with an axis and a turn."""

from _p6_05 import FULL, GREY, MANY, SMALL, axis, cos, models, molecules, page, pi, sin, words

from chb.figlib import figure

UP = [(0, 0, 0), (0, 1.087, 0)] + [(1.0248 * sin(pi / 3 + 2 * pi * i / 3), -0.3623, 1.0248 * cos(pi / 3 + 2 * pi * i / 3))
                                   for i in range(3)]            # methane with one hydrogen upwards


@figure("p6-05-counting-turns", size=(FULL, 2.9), kind="molecule-3d",
        alt="Water, ammonia and methane as balls and sticks, each with a dashed vertical axis and a round arrow. Under them: half "
            "a turn, 2 in all; a third of a turn, 3 in all; a third of a turn, 3 on this axis and 12 in all.")
def f(c):
    page(c, FULL, 2.9)
    for x, name, xyz, y0, s, n in ((2.4, "water", None, 4.35, "half a turn", "2 turns in all"),
                                   (6.75, "ammonia", None, 4.5, "a third of a turn", "3 turns in all"),
                                   (11.1, "methane", UP, 4.0, "a third of a turn", "3 on this axis, 12 in all")):
        view = {"turn": 20, "tilt": 18, "scale": 1.0, "at": (x, y0)}
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), xyz=xyz, **view)
        axis(c, (0, -1.55 if name != "methane" else -1.3, 0), (0, 1.75 if name != "methane" else 2.1, 0), **view)
        words(c, x, 6.95, name)
        pts = [(x + 0.5 * cos(t), 2.75 + 0.17 * sin(t)) for t in (pi * (0.85 + 1.35 * i / 40) for i in range(41))]
        c.path(pts, color=MANY, width=1.4, arrow="->")
        words(c, x, 1.75, s, color=MANY)
        words(c, x, 1.2, n, size=SMALL, color=GREY)
