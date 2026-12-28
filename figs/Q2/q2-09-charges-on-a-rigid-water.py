"""Q2, Chapter 9, fig:spr-water. Three charges on a stiff water molecule and the dipole moment that they make."""

from _q2_09 import EXACT, FIELD, FULL, HYBRID, MEASURED, SMALL, cos, graph, molecule, page, radians, rect, sin, words

from chb.figlib import figure


@figure("q2-09-charges-on-a-rigid-water", size=(FULL, 2.5), kind="molecule-3d",
        alt="Left: a model of water. The oxygen atom has the charge minus 0.834, each hydrogen atom plus 0.417. The bonds are 95.72 picometres "
            "long, the angle is 104.52 degrees. Right: two bars for the dipole moment. The molecule alone in the gas has 1.86 debye, measured. The three "
            "charges make 2.35 debye.")
def fig(c):
    page(c, FULL, 2.5)
    long, angle, q = 95.72, 104.52, 0.417
    moment = 2 * q * long * cos(radians(angle / 2))
    debye = moment * 1.602176634e-19 * 1e-12 / 3.33564e-30
    assert (round(moment, 2), round(debye, 2)) == (48.86, 2.35), (moment, debye)
    h = radians(angle / 2)
    atoms = [("O", (0.0, 0.0, 0.0)), ("H", (-0.9572 * sin(h), -0.9572 * cos(h), 0.0)), ("H", (0.9572 * sin(h), -0.9572 * cos(h), 0.0))]
    at = molecule(c, atoms, (3.3, 4.15), scale=2.1, turn=12, tilt=6, size=1.0, middle=False)
    words(c, at[0][0], at[0][1] + 1.15, "$-$0.834", color=EXACT)
    words(c, at[1][0] - 0.45, at[1][1] - 0.85, "+0.417", color=HYBRID)
    words(c, at[2][0] + 0.45, at[2][1] - 0.85, "+0.417", color=HYBRID)
    words(c, at[2][0] - 0.4, at[2][1] + 1.0, "95.72 pm", pos="right")
    words(c, at[0][0], at[0][1] - 1.35, "104.52°")
    f = graph(c, (8.0, 1.5, 12.8, 5.1), (0, 2), (0, 2.6), (), (0, 1, 2), "", "dipole moment / debye")
    for i, (v, hue, a, b) in enumerate(((1.855, MEASURED, "one molecule", "in the gas"), (debye, FIELD, "the three", "charges"))):
        (x0, y0), (x1, y1) = f(i + 0.25, 0), f(i + 0.75, v)
        rect(c, x0, y0, x1, y1, color=hue, fill=hue, k=0.5)
        words(c, (x0 + x1) / 2, y1 + 0.28, f"{v:.2f}")
        words(c, (x0 + x1) / 2, 1.1, a, size=SMALL)
        words(c, (x0 + x1) / 2, 0.7, b, size=SMALL)
