"""F3, Chapter 12, fig:awt-summary-map. Two ways to a number for your calculator: from the sample itself, and from the table."""

from _f3_12 import HEAVY, LIGHT, MEAN, tint

from chb.figlib import FULL, figure


@figure("f3-12-summary-map", size=(FULL, 2.5), kind="drawing",
        alt="Two rows of boxes with arrows. Upper row, you measure your sample: delta plus 16.2 plus or minus 1.7 per mill; 158.3 heavy atoms in a "
            "million; atomic weight 1.0079843 plus or minus 0.0000003. Lower row, you know nothing about it: any normal material; the interval from "
            "1.00784 to 1.00811; atomic weight 1.00798 plus or minus 0.00008. The last value is 300 times less sure.")
def summary_map(c):
    rows = ((3.6, LIGHT, "you measure your sample", (("the delta", "+16.2 ± 1.7 ‰"), ("heavy atoms", "158.3 in a million"), ("atomic weight", "1.0079843 ± 0.0000003"))),
            (0.0, HEAVY, "you know only that it is normal", (("the material", "any of them"), ("the interval", "[1.00784, 1.00811]"), ("atomic weight", "1.00798 ± 0.00008"))))
    for y, colour, title, boxes in rows:
        c.text((-3.0, y + 1.65), title, pos="right", gap=0, color=colour)
        for i, (head, value) in enumerate(boxes):
            x, w = (0.0, 8.0, 16.6)[i], (3.0, 3.2, 3.7)[i]
            c.rounded_rect(x - w, y - 1.1, x + w, y + 1.1, 0.25, fill=tint(colour, 0.85), color=colour, width=0.8)
            c.text((x, y + 0.45), head, color="muted")
            c.text((x, y - 0.42), value, color=MEAN if i == 2 else "ink")
        c.arrow((3.15, y), (4.65, y), color=colour, width=1.1)
        c.arrow((11.35, y), (12.75, y), color=colour, width=1.1)
