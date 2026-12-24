"""P7, Chapter 3, fig:com-path-of-the-derivation. Four steps from the pull to the length, and one assumption under each."""

from _p7 import STRUT, page
from _p7_ideas import box, link

from chb.figlib import FULL, figure

STEPS = (("1. chance", "how many ions", ("the mean potential", "is all they feel")), ("2. charge", "plus less minus", ("smeared out", "on each ball")),
         ("3. a straight line", "for the curve", ("the potential", "is small")), ("4. the field", "from the charge", ("water is", "a smooth stuff")))


@figure("p7-03-path-of-the-derivation", size=(FULL, 2.3), kind="map",
        alt="Four boxes in a row with arrows: chance, charge, a straight line for the curve, the field from the charge. The fourth leads down to a "
            "box with a thick frame, the Debye length. Under each step stands its assumption: the mean potential is all they feel, "
            "smeared out on each ball, the potential is small, water is a smooth stuff.")
def path(c):
    page(c, FULL, 2.3)
    xs = (1.65, 5.03, 8.41, 11.79)
    b = [box(c, x, 5.05, 2.85, 1.05, [one, two]) for x, (one, two, _) in zip(xs, STEPS, strict=True)]
    for one, two in zip(b, b[1:], strict=False):
        link(c, one, two)
    c.text((0.25, 3.9), STRUT + "we assume:", pos="right", color="mutedtext", gap=0)
    for x, (_, _, words) in zip(xs, STEPS, strict=True):
        for k, w in enumerate(words):
            c.text((x, 3.35 - 0.44 * k), STRUT + w)
    end = box(c, 6.73, 0.85, 6.6, 1.0, ["the potential of an ion in its cloud", "and the Debye length"], strong=True)
    x, y = 13.33, 0.85
    c.path([(xs[3] + 1.425, 5.05), (x, 5.05), (x, y)], width=0.9)
    c.arrow((x, y), (end[0] + end[2] / 2 + 0.05, y), width=0.9)
