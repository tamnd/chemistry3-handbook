"""P4, Chapter 15, fig:clo-summary. The four moves of the chapter in a row."""

from _p4_15 import FULL, HIDDEN, HOI, IOD, IOD2, NEW, OLD, USED, beaker, card, page, pill, road, tint

from chb.figlib import figure


@figure("p4-15-summary-clock",
        size=(FULL, 2.2),
        aspect="auto",
        kind="drawing",
        alt="Four cards in a row with arrows. Derive: HOI with two roads. Find the gap: a flat line and a climbing line that part. "
        "Plan: two rows of cups. Decide: a point with a bar, near one of two lines.")
def summary_clock(c):
    page(c, FULL, 2.2)
    for i, (name, col) in enumerate((("derive", HIDDEN), ("find the gap", OLD), ("plan", USED), ("decide", NEW))):
        x = 0.1 + 3.42 * i
        card(c, x, 0.2, x + 3.0, 5.3, col, tint(col, 0.96))
        c.text((x + 1.5, 4.85), f"{i + 1}  {name}", pos="center", color=col)
        if i < 3:
            c.path([(x + 3.03, 2.75), (x + 3.4, 2.75)], color="muted", width=1.4, arrow="->")
    pill(c, 0.95, 2.7, HOI, HIDDEN, 1.1, 0.7)
    road(c, (1.35, 3.1), (2.2, 3.85), 0.3, NEW, 0.25)
    road(c, (1.35, 2.3), (2.2, 1.55), 0.12, OLD, 0.25)
    c.label((2.55, 3.95), IOD2, pos="center", color=NEW)
    c.label((2.55, 1.4), IOD, pos="center", color=OLD)
    c.text((1.6, 0.65), "a sum below", pos="center")
    c.path([(3.85, 1.6), (3.85, 4.2)], color="muted", width=0.8, arrow="->")
    c.path([(3.85, 1.6), (6.2, 1.6)], color="muted", width=0.8, arrow="->")
    c.segment((3.95, 1.95), (6.05, 1.95), color=OLD, width=1.8)
    c.segment((3.95, 4.0), (6.05, 1.95), color=NEW, width=1.8)
    c.path([(4.3, 2.05), (4.3, 3.55)], width=0.9, arrow="<->")
    c.text((5.02, 0.65), "far apart", pos="center")
    for k in range(3):
        for j, v in ((0, 0.4), (1, 0.85)):
            beaker(c, 7.55 + 0.83 * k, 2.95 - 1.45 * j, 0.62, 0.8, fill=tint(USED, v))
    c.text((8.44, 0.65), "one thing changes", pos="center")
    for x, col in ((10.75, OLD), (12.5, NEW)):
        c.segment((x, 1.4), (x, 4.2), color=col, width=1.4)
    c.segment((12.15, 2.8), (12.95, 2.8), color=HIDDEN, width=1.6)
    c.point((12.55, 2.8), color=HIDDEN, r=2.6)
    c.text((11.86, 0.65), "one of them falls", pos="center")
