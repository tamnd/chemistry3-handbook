"""T4, Chapter 6, Section 1. What the United States did with its sulfur in 2000."""

from _t4_06 import FULL, MASS, figure, page, rect, says, tint, words

H = 2.0
USES = (("phosphate fertilizers", 7.11), ("refineries", 1.96), ("other uses on fields", 1.30), ("metals out of their ores", 0.72), ("all the rest", 1.22))      # million tonnes of sulfur, ober2002
ALL = sum(u[1] for u in USES)
assert [round(100 * m / ALL) for _, m in USES] == [58, 16, 11, 6, 10]


@figure("t4-06-uses-in-percent", size=(FULL, H), kind="graph",
        alt="A bar graph of the uses of sulfur in the United States in 2000 in percent: phosphate fertilizers 58, refineries 16, other uses on fields 11, metals out of their ores 6, all the rest 10.")
def way(c):
    page(c, FULL, H)
    for k, (name, m) in enumerate(USES):
        y, share = 3.95 - 0.8 * k, 100 * m / ALL
        words(c, 4.4, y, name, pos="left")
        rect(c, 4.5, y - 0.25, 4.5 + 0.125 * share, y + 0.25, colour=MASS, fill=tint(MASS, 0.45))
        words(c, 4.6 + 0.125 * share, y, rf"{share:.0f} \%", pos="right")
    says(c, 13.3, 4.75, "computed from a chart of flows")
