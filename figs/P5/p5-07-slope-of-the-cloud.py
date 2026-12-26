"""P5, Chapter 7, fig:ram-slope. The softness of the cloud against the way of a dance: a slope and a valley."""

from _p5 import GREY, RIGHT, SHAKE, STRUT, WRONG, page
from _p5_07 import dioxide

from chb.figlib import figure


def step(q):
    return 0.95 * q + 0.22 * q * q


def valley(q):
    return 0.75 * q * q


@figure("p5-07-slope-of-the-cloud", size=(5.3, 3.0), kind="graph",
        alt="Two graphs of the softness of the cloud against the displacement. Left, the dance in step: the curve rises through the middle, and a dashed line shows its slope. Below it the molecule with short bonds, at rest and with long bonds. Right, the dance against each other: the curve is a valley, and the dashed line in the middle is level. Below it the molecule with the right bond short, at rest, and with the left bond short.")
def slope(c):
    page(c, 5.3, 3.0)
    for x0, f, name, words, colour, moves in (
            (3.3, step, "in step", "a slope", RIGHT, ((0.2, 0, -0.2), (0, 0, 0), (-0.2, 0, 0.2))),
            (10.0, valley, "against each other", "no slope", WRONG, ((-0.06, 0.14, -0.06), (0, 0, 0), (0.06, -0.14, 0.06)))):
        y0 = 4.3
        c.arrow((x0 - 2.6, 2.6), (x0 + 2.8, 2.6), width=0.8)
        c.arrow((x0 - 2.6, 2.6), (x0 - 2.6, 6.4), width=0.8)
        c.path([(x0 + 1.95 * q, y0 + 1.25 * f(q)) for q in (k / 40 - 1.05 for k in range(85))], color=SHAKE, width=1.8)
        t = f(0.01) - f(-0.01)
        c.segment((x0 - 1.5, y0 - 1.25 * 1.5 / 1.95 * t / 0.02), (x0 + 1.5, y0 + 1.25 * 1.5 / 1.95 * t / 0.02), color=GREY, width=1.1, dash="dashed")
        c.circle((x0, y0), 0.08, color=SHAKE, fill=SHAKE, width=0.5)
        c.text((x0 + 0.1, 7.05), STRUT + name)
        c.text((x0 + 0.2, y0 - 0.5), STRUT + words, color=colour, pos="right", size="small", gap=0)
        for k, move in enumerate(moves):
            x = x0 + 2.0 * (k - 1)
            c.segment((x, 2.6), (x, 2.5), width=0.8)
            dioxide(c, x, 1.75, size=0.6, move=move, r=0.17)
        c.text((x0, 1.05), STRUT + "displacement $q$", size="small", pos="below", gap=0)
    c.text((0.35, 6.5), STRUT + "softness of the cloud", pos="right", size="small", gap=0)
    c.text((7.05, 6.5), STRUT + "softness of the cloud", pos="right", size="small", gap=0)
