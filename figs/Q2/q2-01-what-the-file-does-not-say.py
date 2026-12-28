"""Q2, Chapter 1, fig:pln-not-said. Three gaps that the program fills, and four that nobody fills."""
from _q2_01 import BAD, FULL, HYBRID, STRUT, card, figure, lines, page, tint


@figure("q2-01-what-the-file-does-not-say", size=(FULL, 2.6), kind="drawing",
        alt="Two columns. Left, under a blue heading, three things that the program fills in: the unit of length, the first guess of the cloud, the end of the rounds. "
            "Right, under a red heading, four things that nobody fills in: the phase, the temperature, the motion of the nuclei, the other shapes. The boxes on the right are dashed and empty at their end.")
def silent(c):
    page(c, FULL, 2.6)
    lines(c, 3.3, 6.2, "the program fills it in", color=HYBRID)
    lines(c, 10.1, 6.2, "nobody fills it in", color=BAD)
    left = (("unit of length", "ångström"), ("first guess", "clouds of atoms"), ("end of the rounds", "change below a limit"))
    right = ("phase", "temperature", "motion of the nuclei", "other shapes")
    for i, (a, b) in enumerate(left):
        y = 5.05 - 1.6 * i
        card(c, 0.15, y - 0.62, 6.45, y + 0.62, color=HYBRID, fill=tint(HYBRID, 0.92))
        c.text((0.35, y), STRUT + a, pos="right", gap=0)
        c.text((6.25, y), STRUT + b, pos="left", gap=0, color=HYBRID)
    for i, a in enumerate(right):
        y = 5.2 - 1.28 * i
        card(c, 6.95, y - 0.47, 13.3, y + 0.47, color=BAD, dash="dashed")
        c.text((7.15, y), STRUT + a, pos="right", gap=0)
        c.text((13.1, y), STRUT + "?", pos="left", gap=0, color=BAD)
