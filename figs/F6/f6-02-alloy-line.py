"""F6, Chapter 2, fig:alc-alloy-line. The density of gold with silver and of gold with copper. The moving one is interactive/ring-slider."""

from _f6_02 import COPPER, DENSITY, FULL, GOLD, GREY, INK, alloy, curve, figure, page, plane, say

STEPS = [k / 50 for k in range(51)]
TABLE = {"Ag": (10.5, 13.6, 16.0, 17.8, 19.3), "Cu": (8.9, 12.2, 15.0, 17.3, 19.3)}


@figure("f6-02-alloy-line", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the density against the share of gold. Two curves start at silver, 10.5, and at copper, 8.93, and meet at gold, 19.3. Both hang below the dashed straight lines between their ends. "
            "A level line at 15.0 meets the silver curve at 66 percent and the copper curve at 75 percent of gold.")
def line(c):
    page(c, FULL, 3.0)
    at = plane(c, (0.9, 1.25, 9.9, 6.9), (0, 100), (8, 20), (0, 25, 50, 75, 100), (8, 10, 12, 14, 16, 18, 20), "gold, percent of the mass",
               "density in g/cm³")
    for other, colour in (("Ag", "#64748B"), ("Cu", COPPER)):
        for w, printed in zip((0, 0.5, 0.75, 0.9, 1), TABLE[other], strict=True):
            assert abs(alloy(w, other) - printed) < 0.051
        c.segment(at(0, DENSITY[other]), at(100, 19.3), color=colour, width=0.9, dash="dashed")
        curve(c, [at(100 * w, alloy(w, other)) for w in STEPS], colour, 2.0)
        c.circle(at(0, DENSITY[other]), 0.08, color=colour, fill=colour, width=0.4)
    c.circle(at(100, 19.3), 0.1, color=GOLD, fill=GOLD, width=0.4)
    a, b = at(66, 15.0), at(75, 15.0)
    assert abs(alloy(0.66, "Ag") - 15.0) < 0.1 and abs(alloy(0.75, "Cu") - 15.0) < 0.1
    c.segment(at(0, 15.0), b, color=INK, width=0.9, dash="dotted")
    for (x, y), words, side in ((a, "66", -0.02), (b, "75", 0.02)):
        c.segment((x, y), (x, 1.25), color=INK, width=0.9, dash="dotted")
        c.circle((x, y), 0.09, color=INK, fill="white", width=1.1)
        say(c, x + side, 1.5, words, pos="left" if side < 0 else "right")
    say(c, 10.15, at(0, 19.3)[1], "gold, 19.3", pos="right", color="#8A6A12")
    say(c, 10.15, 5.0, ["solid grey:", "gold with silver"], pos="right", color="#475569")
    say(c, 10.15, 3.8, ["solid brown:", "gold with copper"], pos="right", color=COPPER)
    say(c, 10.15, 2.6, ["dashed: straight", "lines, for comparison"], pos="right", color=GREY)
    say(c, at(3, 0)[0], at(0, 12.9)[1], "silver, 10.5", pos="right", color="#475569")
    say(c, at(4, 0)[0], at(0, 8.75)[1], "copper, 8.93", pos="right", color=COPPER)
