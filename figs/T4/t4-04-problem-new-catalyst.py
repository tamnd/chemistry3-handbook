"""T4, Chapter 4, problem. Ammonia against the pressure at 300 and at 450 °C."""

from _t4_04 import FAR, FAST, FULL, curve, figure, page, plot, share, words

H = 2.6


@figure("t4-04-problem-new-catalyst", size=(FULL, H), kind="graph",
        alt="A graph of the ammonia at equilibrium in percent against the pressure from 0 to 200 bar for two temperatures. At 300 degrees Celsius it reaches 24 percent at 20 bar, 39 at 50 bar and 61 at 200 bar. At 450 degrees it reaches 8 percent at 50 bar and 23 at 200 bar.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 10.8, 5.6), (0, 200), (0, 70), (0, 20, 50, 100, 150, 200), (0, 10, 20, 30, 40, 50, 60, 70), "pressure, bar", "ammonia at equilibrium, percent", grid=True)
    for t, ink in ((300, FAR), (450, FAST)):
        curve(c, at, lambda p, t=t: share(t, p) if p else 0, 0, 200, ink, width=2.0, n=120)
        words(c, 10.95, at(0, share(t, 200))[1], f"{t} °C", pos="right", colour=ink)
    words(c, 13.3, 6.15, "model", pos="left", colour="mutedtext")
