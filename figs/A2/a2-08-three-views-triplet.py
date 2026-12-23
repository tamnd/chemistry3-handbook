"""A2, Chapter 8, fig:cpl-three-views. A triplet as you see it, as the neighbours make it, and as you count it."""

from _a2_08 import AXIS, FULL, GREY, PROTON, STRUT, figure, measured, neighbour, page, sheet

assert AXIS


@figure("a2-08-three-views-triplet", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a measured signal with three lines near 1.07 ppm, the middle one twice as high. What the particles do: two coins, "
            "both up, one up and one down in two ways, both down. What the symbols say: two neighbours, two plus one lines, one to two to one, the triplet.")
def views(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("What you see", "What the particles do", "What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 2.16, 6.62), STRUT + words)
    s = sheet(c, (0.4, 4.05, 1.35, 5.9), 1.1, 1.035, (1.09, 1.07, 1.05), axis="shift in ppm")
    measured(c, s, 681)
    for x, pairs in ((5.35, ((True, True),)), (6.73, ((True, False), (False, True))), (8.1, ((False, False),))):
        for j, ups in enumerate(pairs):
            neighbour(c, x - 0.29, 1.6 + 0.95 * j, ups[0], 0.27)
            neighbour(c, x + 0.29, 1.6 + 0.95 * j, ups[1], 0.27)
        c.text((x, 0.75), STRUT + str(len(pairs)), color=PROTON)
    c.segment((4.85, 1.15), (8.6, 1.15), color="ink", width=0.7)
    c.text((6.73, 4.6), STRUT + "one coin for each")
    c.text((6.73, 4.15), STRUT + "neighbour")
    for y, t in ((5.2, "$n = 2$"), (4.2, "$n + 1 = 3$"), (3.2, "$1 : 2 : 1$")):
        c.text((11.25, y), t, size="large")
    c.text((11.25, 2.2), STRUT + "t, a triplet", color=PROTON)
    c.text((11.25, 1.4), STRUT + "The group has three", color="mutedtext")
    c.text((11.25, 0.95), STRUT + "hydrogens. Look next door.", color="mutedtext")
