"""Q2, Chapter 9, fig:spr-summary. The chapter in one picture: the terms, the step, the limits and the tests."""

from _q2_09 import FIELD, FULL, HYBRID, WARN, XTB, page, rect, words

from chb.figlib import figure


@figure("q2-09-summary-balls-and-springs", size=(FULL, 3.5), kind="drawing",
        alt="Four boxes. The energy: stretch, bend, twist, push and pull, charges. The step: pushes, new places, mean push, new speeds. What it never does: "
            "break a bond, move a charge, make a new kind of atom. The tests: total energy flat, half the step, another seed, a measured value.")
def fig(c):
    page(c, FULL, 3.5)
    for (x, y), hue, head, lines in (((0.3, 4.6), FIELD, "the energy: a sum of simple terms", ["stretch, bend, twist", "push and pull of far pairs", "charges"]),
                                     ((7.0, 4.6), XTB, "the step", ["pushes from the places", "new places, new pushes", "new speeds with the mean push"]),
                                     ((0.3, 0.4), WARN, "what it never does", ["break a bond", "move a charge", "make a new kind of atom"]),
                                     ((7.0, 0.4), HYBRID, "the tests", ["is the total energy flat?", "half the step, another seed", "beside a measured value"])):
        rect(c, x, y, x + 6.4, y + 3.8, color=hue, fill=hue, k=0.93, width=1.0)
        words(c, x + 3.2, y + 3.25, head, color=hue)
        for i, s in enumerate(lines):
            words(c, x + 3.2, y + 2.35 - 0.75 * i, s)
