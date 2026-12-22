"""F2, Chapter 6, fig:bat-four-baths. Water, oil, sand and a metal block, each with a flask, its range and its fault. The ranges are those of the table in the text."""

from _f2_06 import COLD, HOT, OIL, SAND, STEEL, dish, hung, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-four-baths", size=(FULL, 2.9), panels=4, kind="drawing",
        alt="Four baths with a flask in each. Water: up to 100 °C, one sees through it, it can run dry. Silicone oil: up to 230 °C, one sees through it, "
            "it can smoke and burn. Sand: 250 °C and more, one does not see the flask in it, it is cool at its surface. Metal block: as far as the "
            "block says, one does not see into it, it fits only one size of flask.")
def baths(water, oil, sand, block):
    for c, name, up, fault in ((water, "water", "to 100 °C", "runs dry"), (oil, "silicone oil", "to 230 °C", "smokes, burns"),
                               (sand, "sand", "250 °C and more", "cool on top"), (block, "metal block", "see the block", "one size only")):
        c.view(-5.2, 5.2, -4.6, 12.0)
        c.caption = name
        c.text((0, -1.5), up, gap=0, size="small")
        c.text((0, -3.2), fault, gap=0, size="small", color=HOT)
    for c, line in ((water, COLD), (oil, OIL), (sand, SAND)):
        dish(c, 0, 0, r=4.4, h=4.4, level=3.4, line=line)
    for i in range(130):
        x, y = -4.2 + (i * 0.618 % 1) * 8.4, 0.35 + (i * 0.755 % 1) * 2.95
        sand.circle((x, y), 0.07, fill=SAND, color=None)
    block.path([(-4.6, 0), (4.6, 0), (4.6, 3.6), (-4.6, 3.6)], closed=True, fill=tint(STEEL, 0.55), width=1.0)
    for c in (water, oil, sand, block):
        hung(c, (0, 0.75), 100, 45, neck=3.4, line="#5B8FB9" if c is not water else "#2C5F88")
