"""T4, Chapter 12, Section 5. The groups of chain lengths against the chance to grow; the still picture of the moving figure."""

from _t4_12 import FULL, GREY, GROUPS, curve, figure, group, page, plot, says, words

H = 3.3
DASH = ("dotted", "dashed", "solid", "dash dot", "densely dashed")


@figure("t4-12-one-number-decides", size=(FULL, H), kind="graph",
        alt="A graph of the share of the mass in percent against the chance alpha from 0 to 1. Methane falls from 100 percent to 0. C2 to C4 has its highest point, 57 percent, near 0.46. C5 to C11 has its highest point, 48 percent, near 0.76. C12 to C20 has its highest point, 30 percent, near 0.88. The share above C20 is near 0 up to 0.7 and then rises steeply to 100 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 12.6, 7.0), (0, 1), (0, 100), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 20, 40, 60, 80, 100), r"chance to grow $\alpha$", "percent of the mass", True, tick=lambda v: f"{v:g}")
    place = ((0.1, 0.35, 0.35, "right"), (0.42, 0.1, 0.4, "center"), (0.70, -0.1, 0.35, "left"), (0.86, -0.1, -0.75, "left"), (0.93, -0.12, 0.25, "left"))
    for (name, lo, hi, ink), dash, (a, dx, dy, pos) in zip(GROUPS, DASH, place):
        curve(c, at, lambda x: 100 * group(lo, hi, x), 0, 0.9999, ink, 2.2, dash, n=200)
        p = at(a, 100 * group(lo, hi, a))
        words(c, p[0] + dx, p[1] + dy, name, pos=pos, colour=ink, halo=True)
    c.segment(at(0.764, 0), at(0.764, 47.6), color=GREY, width=1.0, dash="dashed")
    words(c, at(0.764, 0)[0], 1.5, "0.76", halo=True, colour="mutedtext")
    says(c, 13.3, 7.9, "computed from the formula")
