"""A2, Chapter 9, fig:exh-three-views. The shake in three views: the sheet, two molecules, and the equation."""

from _a2_09 import FULL, GREY, PROTON, STRUT, WRONG, Sheet, balls, figure, page


@figure("a2-09-three-views-swap", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a sheet where a dashed line at 2.6 ppm has gone and a grey line at 4.8 ppm has come. What the particles do: above, an "
            "ethanol with H on oxygen and a molecule with two D; below, the ethanol with D and a water with one H and one D. What the symbols say: "
            "ROH and D2O are in balance with ROD and HOD.")
def three_views(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("(a) What you see", "(b) What the particles do", "(c) What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 2.16, 6.62), STRUT + words)
    s = Sheet(c, (0.35, 4.1, 1.45, 5.6), 5.6, 0.4, "proton", range(1, 6), "shift in ppm", mark=False)
    for at, h in ((3.72, 0.5), (1.25, 0.72)):
        s.bar(at, h, colour=PROTON, width=1.8)
    s.bar(2.6, 0.4, colour=WRONG, width=1.6, dash="dashed")
    s.name(2.6, 0.4, "OH", colour=WRONG)
    s.bar(4.8, 0.45, colour=GREY, width=1.8)
    s.name(4.8, 0.45, "HOD", colour=GREY)
    for y, last, both in ((5.15, "H", ("D", "D")), (2.35, "D", ("H", "D"))):
        balls(c, "ethanol", 6.2, y, last=last)
        balls(c, "water", 7.55, y - 1.05, both=both)
    c.arrow((6.0, 3.75), (6.0, 3.25), color="ink", width=1.4)
    x = 11.25
    c.text((x, 5.1), STRUT + r"R--OH $+$ D$_2$O", size="large")
    for d, a in ((-0.07, 1), (0.07, -1)):
        c.arrow((x + d, 4.6 if a > 0 else 3.85), (x + d, 3.85 if a > 0 else 4.6), color="ink", width=0.9)
    c.text((x, 3.35), STRUT + r"R--OD $+$ HOD", size="large")
    c.segment((9.5, 2.65), (13.0, 2.65), color=GREY, width=0.5)
    c.text((x, 2.1), STRUT + "Count: one H and two D", color="mutedtext")
    c.text((x, 1.6), STRUT + "above and below.", color="mutedtext")
    c.text((x, 0.95), STRUT + "R stands for the frame.", color="mutedtext")
