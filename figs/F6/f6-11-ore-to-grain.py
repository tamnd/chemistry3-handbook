"""F6, Chapter 11, fig:irb-ore-to-grain. A ton of waste, the crude salts, the chlorides and the pure salt on a scale with steps of ten."""

from _f6_11 import CREAM, FULL, GREY, INK, SOURCE, WOOD, arrow, bold, box, figure, math, page, rect, say, tint

STEPS = ((1e6, 1e6, "waste", "1 ton"), (1e4, 2e4, "crude salts", "10 to 20 kg"), (8e3, 8e3, "chlorides", "about 8 kg"), (0.1, 0.1, "pure salt", "0.1 g"))


@figure("f6-11-ore-to-grain", size=(FULL, 2.05), aspect="auto", kind="graph",
        alt="A scale of mass from one ton at the left to a tenth of a gram at the right, with seven steps of ten. Marked are: the waste with one ton, the crude salts with 10 to 20 kilograms, the chlorides with about 8 kilograms, and the pure salt with 0.1 gram. "
            "The road from the ton to the chlorides is marked works, the road from there to the grain is marked shed.")
def grain(c):
    page(c, FULL, 2.05)
    x = lambda g: 1.1 + 1.6 * (6 - math.log10(g))
    c.segment((x(1e6), 1.55), (x(0.1), 1.55), color=GREY, width=1.3)
    for k, w in zip(range(6, -2, -1), ("1 ton", "100 kg", "10 kg", "1 kg", "100 g", "10 g", "1 g", "0.1 g")):
        c.segment((x(10.0**k), 1.46), (x(10.0**k), 1.64), color=GREY, width=1.0)
        say(c, x(10.0**k), 1.15, w, color=GREY)
    rect(c, x(1e6), 2.15, x(8e3), 2.75, WOOD, tint(WOOD, 0.55), 0.9)
    rect(c, x(8e3), 2.15, x(0.1), 2.75, SOURCE, tint(SOURCE, 0.75), 0.9)
    say(c, (x(1e6) + x(8e3)) / 2, 2.45, "in the works")
    say(c, (x(8e3) + x(0.1)) / 2, 2.45, "crystals upon crystals, for years")
    for a, b, name, words in STEPS:
        m = (x(a) + x(b)) / 2
        c.circle((m, 1.55), 0.1, n=30, color=SOURCE, fill=SOURCE)
        if name == "chlorides":
            c.segment((m, 1.65), (m, 4.0), color=GREY, width=0.7)
            say(c, m - 0.05, 4.7, [bold(name), words], pos="right")
        elif name == "crude salts":
            c.segment((x(a), 1.55), (x(b), 1.55), color=SOURCE, width=3.4)
            c.segment((m, 1.65), (m, 3.1), color=GREY, width=0.7)
            say(c, m, 3.8, [bold(name), words], pos="left")
        else:
            c.segment((m, 1.65), (m, 3.1), color=GREY, width=0.7)
            say(c, m, 4.7 if name == "waste" else 3.8, [bold(name), words])
            if name == "waste":
                c.segment((m, 3.1), (m, 4.0), color=GREY, width=0.7)
    say(c, 6.7, 0.4, "each step on the scale is ten times smaller than the step before", color=GREY)
