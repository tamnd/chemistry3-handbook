"""Q2, Chapter 6, fig:ens-six. The three flights and the three turns of a whole water molecule."""

from _q2_06 import FLY, FULL, GREY, SMALL, TURN, cos, figure, models, molecules, page, pi, sin, words

H = 2.9
WATER = ((0, 0.0656, 0), (-0.7572, -0.5209, 0), (0.7572, -0.5209, 0))        # structures/water.yaml, counted from the middle of the masses


@figure("q2-06-six-that-are-not-waves", size=(FULL, H), kind="molecule-3d",
        alt="Six pictures of one water molecule. In the upper row an arrow shows the whole molecule flying to the side, upwards and to the front. In the "
            "lower row a round arrow shows it turning about the same three directions. No distance between two atoms changes in any of the six.")
def f(c):
    page(c, H)
    for i, u in enumerate(((1, 0, 0), (0, 1, 0), (0, 0, 1))):
        x = 3.6 + 3.95 * i
        for row, y in enumerate((5.5, 2.25)):
            view = {"turn": -32, "tilt": 24, "scale": 0.85, "at": (x, y)}
            models.molecule(c, molecules.structure("structures/water.yaml"), xyz=WATER, **view)

            def spot(p, view=view):
                q = models._place(p, view["turn"], view["tilt"], view["at"], view["scale"])[0]
                return float(q[0]), float(q[1])

            if row == 0:
                a, b = ((1.25, 2.3), (0.75, 1.75), (1.9, 3.2))[i]
                c.arrow(spot([a * v for v in u]), spot([b * v for v in u]), color=FLY, width=1.8)
            else:
                far = (1.55, 1.25, 2.5)[i]
                c.segment(spot([-far * v for v in u]), spot([far * v for v in u]), color=GREY, width=0.9, dash="dashed")
                e, g = (u[1], u[2], u[0]), (u[2], u[0], u[1])
                c.path([spot([far * 0.88 * u[m] + 0.32 * (e[m] * cos(t) + g[m] * sin(t)) for m in range(3)])
                        for t in [pi * (-0.15 + 1.6 * n / 40) for n in range(41)]], color=TURN, width=1.4, arrow="->")
    words(c, 0.2, 5.6, ["three", "flights"], pos="right", color=FLY)
    words(c, 0.2, 2.4, ["three", "turns"], pos="right", color=TURN)
    words(c, 6.73, 0.3, "Nothing is bent and nothing is stretched, so no spring pulls back.", size=SMALL, color=GREY)
