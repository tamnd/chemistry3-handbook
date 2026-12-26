"""P7, Chapter 4, fig:lay-path-of-the-sheet. Four steps from the chance to the charge of the wall."""

from _p7 import STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure

STEPS = (("1. chance", "how many ions", ("ions are points", "")), ("2. balance", "push equals pull", ("the haze", "stands still")),
         ("3. the field", "from the charge", ("along one line:", "a flat wall")), ("4. add up", "from far away in", ("far away all", "is quiet")))


@figure("p7-04-path-of-the-sheet", size=(FULL, 2.0), kind="map",
        alt="Four boxes in a row with arrows: chance, balance, the field, add up. The fourth leads down to a box with a thick frame, the charge of the "
            "wall. Under each step stands what it needs: ions are points, the haze stands still, along one line at a flat wall, far away all is quiet.")
def path(c):
    page(c, FULL, 2.0)
    xs = (1.65, 5.03, 8.41, 11.79)
    b = [box(c, x, 4.3, 2.85, 1.05, [one, two], strong=k == 1) for k, (x, (one, two, _)) in enumerate(zip(xs, STEPS, strict=True))]
    for one, two in zip(b, b[1:], strict=False):
        link(c, one, two)
    c.text((0.25, 3.3), STRUT + "we need:", pos="right", color="mutedtext", gap=0)
    for x, (_, _, words) in zip(xs, STEPS, strict=True):
        for k, w in enumerate(words):
            c.text((x, 2.75 - 0.44 * k), STRUT + w)
    end = box(c, 6.73, 0.8, 6.6, 1.0, ["the charge of the wall", r"$\sigma \propto \sqrt{c}\,\sinh(f\varphi_0/2)$"], strong=True)
    x, y = 13.33, 0.8
    c.path([(xs[3] + 1.425, 4.3), (x, 4.3), (x, y)], width=0.9)
    c.arrow((x, y), (end[0] + end[2] / 2 + 0.05, y), width=0.9)
