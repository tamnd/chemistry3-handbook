"""P4, Chapter 11, fig:hel-enzyme-and-surface. The pocket of an enzyme and the place on a surface side by side."""

from _p4_11 import FULL, NEW, UNDER, enzyme, free, page, tint, tray

from chb.figlib import figure

ROWS = (("empty", ("waits for S", 0), ("waits for a molecule of gas", 0)),
        ("share of the full", ("\\frac{[\\mathrm{S}]}{K_\\mathrm{M}+[\\mathrm{S}]}", 1), ("\\frac{Kp}{1+Kp}", 1)),
        ("half full", ("\\text{at }[\\mathrm{S}] = K_\\mathrm{M}", 1), ("\\text{at }p = 1/K", 1)),
        ("all full", ("r_\\mathrm{max} = k_2[\\mathrm{E}]_0", 1), ("r = k", 1)),
        ("how many", ("count them by weighing", 0), ("you must measure the places", 0)))
HIGH = (0.85, 1.25, 0.85, 0.85, 0.85)


@figure("p4-11-enzyme-and-surface", size=(FULL, 3.3), kind="drawing",
        alt="Two columns. Left the pocket of an enzyme with S in it, right a row of places with guests. Rows compare them: what the empty one waits "
            "for, the share of the full ones, when half are full, the rate when all are full, and how one counts them.")
def both(c):
    page(c, FULL, 3.3)
    a, b = 5.4, 10.6
    enzyme(c, a - 0.7, 6.55, 0.62, "S", letters=True)
    free(c, a + 0.75, 7.1)
    c.text((0.15, 6.9), "pocket and place", pos="right", gap=0, color="muted")
    tray(c, b - 1.25, 7.0, ["A.AA."], 0.5, letters=False)
    y = 5.7
    for i, ((name, one, two), h) in enumerate(zip(ROWS, HIGH, strict=True)):
        last = i == len(ROWS) - 1
        c.polygon([(0.05, y - h + 0.04), (13.4, y - h + 0.04), (13.4, y - 0.04), (0.05, y - 0.04)], color=None,
                  fill=tint(NEW, 0.82) if last else tint("ink", 0.96), layer=UNDER)
        c.text((0.15, y - h / 2), name, pos="right", gap=0)
        for x, (words, math) in ((a, one), (b, two)):
            (c.label if math else c.text)((x, y - h / 2), words, pos="center")
        y -= h
