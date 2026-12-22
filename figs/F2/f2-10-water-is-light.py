"""F2, Chapter 10, fig:mel-water-light. 2.00 g of benzoic acid with 0.03 g of water, counted by mass and by molecules."""

from _f2_10 import CRYSTAL, MELT, tint

from chb.figlib import WIDE, figure

ACID, WATER = 2.00 / 122.12, 0.03 / 18.015        # mol
BY_MASS, BY_COUNT = 100 * 0.03 / 2.03, 100 * WATER / (ACID + WATER)
assert round(BY_MASS, 1) == 1.5 and round(BY_COUNT) == 9


@figure("f2-10-water-is-light", size=(WIDE, 1.7), kind="graph",
        alt="Two bars of the same length for one wet sample of benzoic acid. By mass the water is 1.5 percent of the bar. By the number of molecules it is 9 percent.")
def water_is_light(c):
    c.view(-2.6, 13.2, -0.4, 3.6)
    for y, name, share in ((2.1, "by mass", BY_MASS), (0.3, "by number", BY_COUNT)):
        cut = 10 - share / 10
        c.polygon([(0, y), (cut, y), (cut, y + 1), (0, y + 1)], fill=tint(CRYSTAL, 0.72), color=CRYSTAL, width=0.8)
        c.polygon([(cut, y), (10, y), (10, y + 1), (cut, y + 1)], fill=tint(MELT, 0.2), color=MELT, width=0.8)
        c.text((-0.2, y + 0.5), name, pos="left", gap=2)
        c.text((cut / 2, y + 0.5), "benzoic acid", gap=0, size="small")
        c.text((10, y + 0.5), rf"{share:.1f} \% water" if share < 5 else rf"{share:.0f} \% water", pos="right", color=MELT, gap=4)
