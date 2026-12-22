"""F3, Chapter 12, fig:awt-what-stays-fixed. Three borons between the same two masses. The masses are those of refs/nistisotopes2015.yaml,
the first two atomic weights are the ends of the interval in elements.yaml, and the third boron is made up: 96 of 100 atoms light."""

from _f3_12 import HEAVY, LIGHT, MEAN, WEIGHT

from chb.figlib import FULL, figure

B10, B11 = 10.01293695, 11.00930536
LOW, HIGH = (float(v) for v in WEIGHT["B"]["interval"])
SORTED = 0.96 * B10 + 0.04 * B11
ROWS = (("lower end of the table", LOW), ("upper end of the table", HIGH), ("sorted for a reactor", SORTED))
assert (LOW, HIGH, f"{SORTED:.2f}") == (10.806, 10.821, "10.05")
assert [round(100 * (B11 - a) / (B11 - B10)) for a in (LOW, HIGH)] == [20, 19]


@figure("f3-12-what-stays-fixed", size=(FULL, 2.2), kind="graph",
        alt="Three rows, each a line from 10.013 to 11.009 u with a disc for the light atoms at the left end and one for the heavy atoms at "
            "the right end. In the first two rows the heavy disc is large and the mean is at 10.806 and 10.821. In the third row the "
            "light disc is large and the mean is at 10.05.")
def what_stays_fixed(c):
    def x(m):
        return 8.6 * (m - B10)
    for i, (name, a) in enumerate(ROWS):
        y = -1.45 * i
        light = (B11 - a) / (B11 - B10)
        c.segment((x(B10), y), (x(B11), y), color="muted", width=1.0)
        for m, s, colour in ((B10, light, LIGHT), (B11, 1 - light, HEAVY)):
            c.circle((x(m), y), 0.42 * s ** 0.5, fill=colour, color=colour, width=0.4)
        c.polygon([(x(a), y - 0.02), (x(a) - 0.2, y - 0.4), (x(a) + 0.2, y - 0.4)], fill=MEAN, color="#FFFFFF", width=0.7)
        c.text((x(a) + (0 if i < 2 else 0.55), y + 0.34), f"{a:.3f}" if i < 2 else f"{a:.2f}", pos="center", color=MEAN)
        c.text((-0.9, y), name, pos="left", gap=0)
        c.text((x(B11) + 0.9, y), f"{100 * light:.0f} light, {100 - round(100 * light)} heavy", pos="right", gap=0, color="muted")
    c.text((x(B10), 1.0), "10.013 u", color=LIGHT)
    c.text((x(B11), 1.0), "11.009 u", color=HEAVY)
