"""F3, Chapter 6, fig:prp-which-method. Four questions that lead to a way of combining."""

from _f3_06 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

ROWS = (("Do two inputs share a cause?", "yes", "write the cause as its own input", READ),
        ("Only sums and differences?", "yes", "add squares in grams", SPREAD),
        ("Only products and quotients?", "yes", "add squares in percent", SPREAD),
        ("Is the step up like the step down?", "yes", "move one input at a time", SPREAD))


@figure("f3-06-which-method", size=(FULL, 3.3), kind="graph",
        alt="Four questions, one below the other, each with an arrow to the right for yes. A shared cause: write it as its own input. Only sums and differences: "
            "squares in grams. Only products and quotients: squares in percent. Step up like the step down: move one input at a time. If all answers are "
            "no: give both ends, or send a crowd through the formula.")
def which_method(c):
    def box(x, y, w, t, colour):
        c.polygon([(x, y - 0.38), (x + w, y - 0.38), (x + w, y + 0.38), (x, y + 0.38)], color=colour, width=0.9, fill=tint(colour, 0.85))
        c.text((x + w / 2, y), t)
    for i, (question, yes, way, colour) in enumerate(ROWS):
        y = -1.35 * i
        c.text((0, y), question, pos="right", gap=0)
        c.arrow((6.1, y), (8.3, y), width=1.0)
        c.text((7.1, y + 0.27), yes, color="muted")
        box(8.4, y, 6.0, way, colour)
        c.arrow((2.6, y - 0.4), (2.6, y - 1.35 + (0.4 if i < 3 else 0.45)), width=1.0)
        if i:
            c.text((2.8, y - 0.68), "no", pos="right", gap=0, color="muted")
        else:
            c.text((2.8, y - 0.68), "no, or done", pos="right", gap=0, color="muted")
    box(0, -5.4, 9.2, "give both ends, or send a crowd through the formula", MEAN)
