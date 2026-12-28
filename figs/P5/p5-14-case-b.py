"""P5, Chapter 14, fig:unk-case-b. The two needles of bottle B, and its groups of teeth."""

from _p5_14 import BLUE, FULL, RED, figure, lines, mark, page, say, says, strip

H = 3.45
ALL = lines("nh3").values()
GROUPS = [min(ALL, key=lambda v, w=w: abs(v - w)) for w in (1007.6, 1027.1, 1046.4, 1065.6, 1084.6, 1103.5, 1122.1, 1140.7, 1159.0, 1177.0, 1195.0)]
STEPS = [round(b - a, 1) for a, b in zip(GROUPS, GROUPS[1:])]
assert 17.5 < min(STEPS) and max(STEPS) < 19.9, STEPS


@figure("p5-14-case-b", size=(FULL, H), kind="graph",
        alt="Two strips of bottle B. The upper one goes from 838 to 996 and has two deep places, at 931 and at 966. The lower one goes from 1000 to 1212 and has groups of teeth, one after the other at nearly equal distances.")
def draw(c):
    page(c, FULL, H)
    x = strip(c, "nh3", 5.4, 2.4, 838, 996, range(840, 991, 20), "B", strips=["2"])
    for v, w in ((931, "931"), (966, "966")):
        mark(c, x(v), 8.0, RED, r=-0.1)
        say(c, x(v), 8.5, w, pos="center", color=RED)
    x = strip(c, "nh3", 1.35, 2.4, 1000, 1212, range(1000, 1211, 20), "", strips=["3"])
    for v in GROUPS:
        mark(c, x(v), 4.0, BLUE, r=-0.09)
    say(c, (x(GROUPS[4]) + x(GROUPS[5])) / 2, 4.45, f"steps from {max(STEPS):.1f} to {min(STEPS):.1f} cm⁻¹", pos="center", color=BLUE)
    say(c, 0.1, 0.35, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.35, "measured")
