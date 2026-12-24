"""F7, Chapter 7, fig:apt-weights. Six moves in six boxes, and the table with one column for each class."""

from _f7_07 import DARK, KIND, page, square, tint

from chb.figlib import FULL, figure

SIX = (("E", "E"), ("C_3", "C3"), ("C_3^2", "C3"), (r"\sigma_1", "sv"), (r"\sigma_2", "sv"), (r"\sigma_3", "sv"))
VALUE = {"E": 12, "C3": 0, "sv": 2}


@figure("f7-07-weights-of-the-classes", size=(FULL, 2.2), kind="drawing",
        alt="Six boxes for the six moves of ammonia, with the numbers 12, 0, 0, 2, 2, 2. Braces join them to three columns: 1 times 12, 2 times 0 and 3 times 2. The sum is 18, and 18 divided by 6 is 3.")
def weights(c):
    page(c, FULL, 2.2)
    w = 1.5
    for k, (word, name) in enumerate(SIX):
        x, color = 0.35 + 1.62 * k, KIND[name[0]]
        square(c, (x, 3.45), (x + w, 4.45), color=color, fill=tint(color, 0.85), width=1.2)
        c.label((x + w / 2, 3.95), str(VALUE[name]), pos="center", size="large")
        c.label((x + w / 2, 4.85), word, pos="center", color=color)
    a = 0
    for name, many in (("E", 1), ("C3", 2), ("sv", 3)):
        x0, x1 = 0.35 + 1.62 * a, 0.35 + 1.62 * (a + many - 1) + w
        c.path([(x0 + 0.05, 3.3), (x0 + 0.05, 3.1), (x1 - 0.05, 3.1), (x1 - 0.05, 3.3)], color=DARK, width=1.0)
        c.segment(((x0 + x1) / 2, 3.1), ((x0 + x1) / 2, 2.75), width=1.0, color=DARK)
        c.label(((x0 + x1) / 2, 2.3), rf"{many}\times {VALUE[name]}", pos="center", size="large", color=KIND[name[0]])
        c.label(((x0 + x1) / 2, 1.55), rf"= {many * VALUE[name]}", pos="center", size="large")
        a += many
    total = sum(VALUE[n] for _, n in SIX)
    assert total == 18
    c.segment((10.25, 1.2), (10.25, 4.9), color="light", width=0.9)
    c.label((11.8, 3.95), rf"{total}\,/\,6 = {total // 6}", pos="center", size="large")
    c.text((11.8, 2.3), "sum over")
    c.text((11.8, 1.8), "six moves")
    c.text((5.1, 0.6), "three columns, but six moves", color="mutedtext")
