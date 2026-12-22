"""P1, Chapter 14, fig:sti-four-charges. Two dipoles in one line, and the four pairs of charges between them."""

from _p1_14 import HOT, PULL

from chb.figlib import FULL, figure, tint

D, APART, BALL = 1.5, 5.4, 0.3
CHARGES = ((0.0, "−"), (D, "+"), (APART, "−"), (APART + D, "+"))
ROWS = ((1, 2, "r - d", "pull"), (0, 2, "r", "push"), (1, 3, "r", "push"), (0, 3, "r + d", "pull"))


@figure("p1-14-four-charges", size=(FULL, 2.5), kind="drawing",
        alt="Four charges on one line: minus at 0, plus at d, minus at r and plus at r plus d. The first two are one molecule "
            "and the last two the other. Below, four lines join the pairs. The inner pair is r minus d apart and pulls. "
            "Minus and minus are r apart and push, and so are plus and plus. The outer pair is r plus d apart and pulls.")
def four_charges(c):
    for x in (0.0, APART):
        c.rounded_rect(x - 0.55, -0.55, x + D + 0.55, 0.55, 0.5, fill=tint(PULL, 0.85), width=0.8)
        c.segment((x, 0), (x + D, 0), width=1.2)
    for (x, sign), where in zip(CHARGES, ("0", "d", "r", "r + d"), strict=True):
        c.circle((x, 0), BALL, fill="white", width=1.0)
        c.text((x, 0), sign, pos="center", halo=False)
        c.label((x, 0.95), where, pos="center")
        c.segment((x, -0.55), (x, -3.45), color="muted", width=0.5)
    c.text((-0.95, 0.95), "place on the line:", pos="left")
    for k, (i, j, far, does) in enumerate(ROWS):
        y, colour = -1.05 - 0.75 * k, PULL if does == "pull" else HOT
        a, b = CHARGES[i][0], CHARGES[j][0]
        c.segment((a, y), (b, y), color=colour, width=1.8, dash="dashed" if does == "pull" else "solid")
        for x in (a, b):
            c.circle((x, y), 0.08, fill=colour, color=None)
        c.label((APART + D + 0.55, y), far, pos="right")
        c.text((APART + D + 2.0, y), f"apart: {does}", pos="right", color=colour)
    c.view(-4.2, 11.4, -3.6, 1.3)
