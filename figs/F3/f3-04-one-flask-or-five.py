"""F3, Chapter 4, fig:tru-one-flask-or-five. What the five results of Ana share, and what those of Ben share."""

from _f3_04 import LATER, READ, tint

from chb.figlib import WIDE, figure

ANA = ["6.41", "6.43", "6.42", "6.40", "6.44"]         # the table at the start of the section, in g/L; made up
BEN = ["6.36", "6.47", "6.42", "6.31", "6.49"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


def flask(c, x, y, colour):
    """A flask of base solution with its foot at (x, y)."""
    c.polygon([(x - 0.75, y), (x + 0.75, y), (x + 0.42, y + 0.8), (x - 0.42, y + 0.8)], fill=tint(colour, 0.45), color=None)
    c.path([(x - 0.22, y + 1.8), (x - 0.22, y + 1.3), (x - 0.75, y), (x + 0.75, y), (x + 0.22, y + 1.3), (x + 0.22, y + 1.8)],
           width=0.9)


@figure("f3-04-one-flask-or-five", size=(WIDE, 2.5), kind="drawing",
        alt="Two plans. Ana: one flask of base solution, and lines from it to five results. Ben: five flasks, one for each day "
            "from Monday to Friday, and one line from each flask to one result.")
def one_flask_or_five(c):
    xs = [4.2 + 2.9 * k for k in range(5)]
    c.text((0, 6.7), "Ana", pos="right", gap=0, color=READ)
    c.text((0, 6.0), "one morning", pos="right", gap=0, color="muted", size="footnotesize")
    flask(c, xs[2], 6.4, READ)
    for x, v in zip(xs, ANA, strict=True):
        c.segment((xs[2] + 0.12 * (x - xs[2]), 6.25), (x, 5.0), color=READ, width=0.9)
        c.text((x, 4.6), v, pos="center")
    c.text((0, 1.9), "Ben", pos="right", gap=0, color=LATER)
    c.text((0, 1.2), "one week", pos="right", gap=0, color="muted", size="footnotesize")
    for x, v, d in zip(xs, BEN, DAYS, strict=True):
        flask(c, x, 1.3, LATER)
        c.segment((x, 1.15), (x, 0.35), color=LATER, width=0.9)
        c.text((x, -0.05), v, pos="center")
        c.text((x, -0.8), d, pos="center", size="footnotesize", color="muted")
