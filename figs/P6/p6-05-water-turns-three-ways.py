"""P6, Chapter 5, fig:stp-water-axes. The still picture of the moving figure: the three axes of a water molecule."""

from _p6_05 import FULL, GREY, MANY, SMALL, WATER_TURNS, WAY, axis, cos, models, molecules, page, pi, sin, words

from chb.figlib import figure

WATER = ((0, 0.1173, 0), (-0.7572, -0.4692, 0), (0.7572, -0.4692, 0))         # structures/water.yaml, O, H, H
MIDDLE = 0.1173 - 2 * 1.008 * (0.1173 + 0.4692) / 18.015            # the middle of the masses, on the axis between the hydrogens


@figure("p6-05-water-turns-three-ways", size=(FULL, 3.0), kind="molecule-3d",
        alt="Three pictures of one water molecule with a dashed axis and a round arrow. First the axis beside the line of the two "
            "hydrogens: 40.11 kelvin. Then the axis between the hydrogens, through the oxygen: 20.88 kelvin. Then the axis that "
            "stands on the plane of the molecule: 13.36 kelvin.")
def f(c):
    page(c, FULL, 3.0)
    xyz = [(x, y - MIDDLE, z) for x, y, z in WATER]
    assert [f"{t:.2f}" for t in WATER_TURNS] == ["40.11", "20.88", "13.36"]
    for i, (x, s, u) in enumerate(((2.3, "from side to side", (1, 0, 0)), (6.75, "through the oxygen", (0, 1, 0)),
                                   (11.2, "across the plane", (0, 0, 1)))):
        view = {"turn": -32, "tilt": 24, "scale": 1.0, "at": (x, 4.0)}
        models.molecule(c, molecules.structure("structures/water.yaml"), xyz=xyz, **view)
        far = 1.75 if i < 2 else 2.0
        axis(c, tuple(-far * v for v in u), tuple(far * v for v in u), **view)
        a, b = (u[1], u[2], u[0]), (u[2], u[0], u[1])
        pts = []
        for n in range(41):
            t = pi * (-0.15 + 1.6 * n / 40)
            p = [far * 0.86 * u[m] + 0.3 * (a[m] * cos(t) + b[m] * sin(t)) for m in range(3)]
            q = models._place(p, view["turn"], view["tilt"], view["at"], view["scale"])[0]
            pts.append((float(q[0]), float(q[1])))
        c.path(pts, color=MANY, width=1.3, arrow="->")
        words(c, x, 6.95, s, color=MANY)
        words(c, x, 1.2, r"$\theta_" + str(i + 1) + "$ = " + f"{WATER_TURNS[i]:.2f} K", color=WAY)
    words(c, 6.75, 0.45, "The nearer the hydrogens are to the axis, the larger the step.", size=SMALL, color=GREY)
