"""F3, Chapter 4, fig:tru-summary-map. Four ways to deal with a bias, as four small lines with the true value."""

from _f3_04 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure

STEP = 6.2


@figure("f3-04-summary-map", size=(FULL, 2.3), kind="drawing",
        alt="Four panels, each with a dashed line for the true value. 1, take the cause away: an arrow leads from a dot at the "
            "side to a dot on the line; the zero without a coin. 2, let it cancel: two dots at the same distance to the "
            "right, and only their gap counts; A, B, A. 3, correct it: a dot moves back by an arrow and gets a short bar; "
            "the push of the air. 4, carry it: a dot stays at the side with a long bar that reaches over the line; the "
            "rod of Youden.")
def summary_map(c):
    heads = [("1  take it away", "the coin under", "the card"), ("2  let it cancel", "A, B, A, and", "the dummy globe"),
             ("3  correct it", "the push of", "the air"), ("4  carry it", "the shift of", "the rod")]
    for i, (head, one, two) in enumerate(heads):
        x = i * STEP
        c.path([(x, 0.2), (x, 4.2)], color="ink", width=0.9, dash="dashed")
        c.segment((x - 2.2, 0.2), (x + 3.2, 0.2), width=0.6)
        c.text((x + 0.5, 5.0), head, pos="center")
        c.text((x + 0.5, -0.55), one, pos="center", color="muted")
        c.text((x + 0.5, -1.25), two, pos="center", color="muted")

    def dot(x, y, hollow=False):
        c.point((x, y), color=READ, r=3.0, hollow=hollow)

    def bar(x, y, half):
        c.segment((x - half, y), (x + half, y), color=SPREAD, width=1.4)
        for e in (x - half, x + half):
            c.segment((e, y - 0.2), (e, y + 0.2), color=SPREAD, width=1.2)

    # 1: the cause is gone, and the next reading is right.
    dot(1.9, 3.1, True)
    c.path([(1.55, 2.75), (2.25, 3.45)], color=MEAN, width=1.3)
    c.path([(1.55, 3.45), (2.25, 2.75)], color=MEAN, width=1.3)
    bar(0, 1.4, 0.55)
    dot(0, 1.4)
    # 2: both are off by the same bias, and the difference is right.
    x = STEP
    for y in (3.1, 1.4):
        c.arrow((x, y), (x + 1.75, y), color=MEAN, width=1.1)
        dot(x + 1.95, y)
    c.arrow((x + 1.95, 2.45), (x + 1.95, 2.78), color=READ, width=0.9)
    c.arrow((x + 1.95, 2.05), (x + 1.95, 1.72), color=READ, width=0.9)
    # 3: the reading is moved back.
    x = 2 * STEP
    dot(x + 1.95, 3.1, True)
    c.arrow((x + 1.7, 2.95), (x + 0.2, 1.65), color=MEAN, width=1.1)
    bar(x, 1.4, 0.75)
    dot(x, 1.4)
    # 4: the result stays where it is, and the bar grows.
    x = 3 * STEP
    dot(x + 0.9, 3.1, True)
    bar(x + 0.9, 3.1, 0.4)
    bar(x + 0.9, 1.4, 1.75)
    dot(x + 0.9, 1.4)
