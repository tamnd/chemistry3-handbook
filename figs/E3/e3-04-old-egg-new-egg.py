"""E3, Chapter 4, fig:egg-old-new. How much of the ovalbumin is S-ovalbumin on the day of laying and after half a year."""

from _e3_04 import FULL, INK, PROTEIN, Plot, figure, lines, page, tint, words


@figure("e3-04-old-egg-new-egg", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two bars of equal length, one hundred percent of the ovalbumin. New egg: 95 percent opens at 77 degrees Celsius and 5 "
            "percent at 83.5 degrees. After half a year in the cold: 20 percent opens at 77 degrees and 80 percent at 83.5 degrees.")
def old_new(c):
    page(c, FULL, 2.3)
    p = Plot(c, (2.9, 1.1, 12.9, 4.4), (0, 100), (0, 10))
    p.axes(range(0, 101, 20), xlabel="share of the ovalbumin / percent", left=False)
    pale, dark = tint(PROTEIN, 0.75), tint(PROTEIN, 0.25)
    for y, first, name in ((7.4, 95, ("new egg",)), (2.7, 20, ("half a year", "in the cold"))):
        for a, b, fill in ((0, first, pale), (first, 100, dark)):
            (x0, y0), (x1, y1) = p.at(a, y - 1.5), p.at(b, y + 1.5)
            c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=INK, fill=fill, width=0.9)
        lines(c, 2.7, p.at(0, y)[1] + 0.23 * (len(name) - 1), name, pos="left")
        p.text(first / 2, y, str(first))
        if first < 90:
            p.text((first + 100) / 2, y, str(100 - first), color="white")
    p.text(97.5, 9.6, "5")
    for x, fill, text in ((2.9, pale, "opens at 77 °C"), (7.6, dark, "opens at 83.5 °C")):
        c.polygon([(x, 4.95), (x + 0.5, 4.95), (x + 0.5, 5.35), (x, 5.35)], color=INK, fill=fill, width=0.8)
        words(c, x + 0.7, 5.15, text, pos="right")
