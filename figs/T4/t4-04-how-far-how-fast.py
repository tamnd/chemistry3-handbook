"""T4, Chapter 4, Section 3. How far the reaction can go and how fast it goes, against the same temperature."""

from _t4_04 import FAR, FAST, FULL, curve, figure, mark, page, plot, rate, share, words

H = 3.45


@figure("t4-04-how-far-how-fast", size=(FULL, H), kind="graph",
        alt="Two graphs above each other with the same axis of temperature from 300 to 550 degrees Celsius. Above, the ammonia at equilibrium at 200 bar falls from 61 percent to 10. Below, the speed of a model catalyst rises from almost nothing to 7.5 times its value at 450 degrees. Squares mark 400 and 450 degrees: 34 and 23 percent, 0.29 and 1.")
def way(c):
    page(c, FULL, H)
    top = plot(c, (1.2, 4.95, 10.4, 7.7), (300, 550), (0, 70), (), (0, 20, 40, 60), "", "", grid=True)
    low = plot(c, (1.2, 1.1, 10.4, 3.85), (300, 550), (0, 8), (300, 350, 400, 450, 500, 550), (0, 2, 4, 6, 8), "temperature, °C", "", grid=True, drop=0.75)
    words(c, 0.95, 8.35, "How far? Ammonia at equilibrium at 200 bar, percent", pos="right", colour=FAR)
    words(c, 0.95, 4.5, "How fast? Speed, with 1 at 450 °C", pos="right", colour=FAST)
    curve(c, top, lambda t: share(t, 200), 300, 550, FAR, width=2.0)
    curve(c, low, rate, 300, 550, FAST, width=2.0)
    for t, far, fast in ((400, "34", "0.29"), (450, "23", "1")):
        for y0, y1 in ((1.1, 4.2), (4.8, top(t, share(t, 200))[1])):
            c.segment((low(t, 0)[0], y0), (low(t, 0)[0], y1), color="mutedtext", width=0.8, dash="dotted")
        x, y = top(t, share(t, 200))
        mark(c, x, y, FAR)
        words(c, x + 0.1, y + 0.25, far, pos="right", colour=FAR)
        x, y = low(t, rate(t))
        mark(c, x, y, FAST)
        words(c, x - 0.1, y + 0.28, fast, pos="left", colour=FAST)
    words(c, 10.7, 6.6, ["Heat", "gives", "less."], pos="right", colour=FAR)
    words(c, 10.7, 2.6, ["Heat gives", "it sooner."], pos="right", colour=FAST)
    words(c, 13.3, 0.25, "both curves: model", pos="left", colour="mutedtext")
