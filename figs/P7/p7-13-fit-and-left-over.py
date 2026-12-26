"""P7, Chapter 13, fig:pwr-fit-and-left-over. What two fits leave over."""

from _p7_13 import CEILING, DOTS, MARK, THREE, TWO, graph, measured, misses, page, say

from chb.figlib import FULL, figure


@figure("p7-13-fit-and-left-over", size=(FULL, 2.6), kind="graph",
        alt="Measured minus computed in millivolts, from -5 to 5, against current density from 0 to 1.9. Open squares, two losses: a bow that begins at 0, sinks to -3.5, climbs to 3.1 and falls to -4.6 at the last load. "
            "Filled dots, three losses: a smaller bow that stays between -2.2 and 3.2 and ends near 0.")
def left_over(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 2), (-5, 5), (1.4, 1.2, 9.4, 5.75), (0, 0.5, 1, 1.5, 2), (-4, -2, 0, 2, 4), "current density, A/cm²", "measured minus computed, mV", yl=["−4", "−2", "0", "2", "4"])
    c.segment(f(0, 0), f(2, 0), width=0.9)
    two, three = misses(TWO), misses(THREE, CEILING)
    for ms, dash in ((two, "dashed"), (three, "solid")):
        c.path([f(j, m) for (j, _), m in zip(DOTS, ms, strict=True)], color="muted" if dash == "dashed" else "accent", width=0.7, dash=dash)
    for (j, _), m in zip(DOTS, two, strict=True):
        x, y = f(j, m)
        c.path([(x - 0.08, y - 0.08), (x + 0.08, y - 0.08), (x + 0.08, y + 0.08), (x - 0.08, y + 0.08)], closed=True, width=0.9, fill="white", layer=MARK)
    measured(c, [f(j, m) for (j, _), m in zip(DOTS, three, strict=True)], colour="accent", r=0.08)
    x = 9.9
    c.path([(x, 4.72), (x + 0.16, 4.72), (x + 0.16, 4.88), (x, 4.88)], closed=True, width=0.9, fill="white", layer=MARK)
    say(c, (x + 0.2, 4.8), "two losses", gap=3)
    measured(c, [(x + 0.08, 4.1)], colour="accent", r=0.08)
    say(c, (x + 0.2, 4.1), "three losses", gap=3)
    c.segment((x + 0.08, 2.65), (x + 0.08, 3.1), width=1.6)
    say(c, (x + 0.2, 2.875), "scatter of one", gap=3)
    say(c, (x + 0.2, 2.4), "reading: less than", gap=3)
    say(c, (x + 0.2, 1.95), "this bar", gap=3)
    assert abs(f.ky * 1.0 - 0.455) < 1e-9
