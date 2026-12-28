"""T4, Chapter 4, check of Section 2. Ammonia against the pressure for three temperatures."""

from _t4_04 import FAR, FAST, FULL, curve, figure, page, plot, share, words

H = 2.6


@figure("t4-04-check-read-a-point", size=(FULL, H), kind="graph",
        alt="A graph of the ammonia at equilibrium in percent against the pressure from 0 to 300 bar, for three temperatures A, B and C without a name. A rises to 41 percent, B to 30 percent and C to 20 percent at 300 bar. All three curves bend to the right.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 11.4, 5.6), (0, 300), (0, 50), (0, 50, 100, 150, 200, 250, 300), (0, 10, 20, 30, 40, 50), "pressure, bar", "ammonia at equilibrium, percent", grid=True)
    for t, name, ink in ((400, "A", FAR), (450, "B", "#B08900"), (500, "C", FAST)):
        curve(c, at, lambda p, t=t: share(t, p) if p else 0, 0, 300, ink, width=1.8, n=60)
        words(c, 11.55, at(0, share(t, 300))[1], name, pos="right", colour=ink)
    words(c, 13.3, 6.15, "model, ideal gases", pos="left", colour="mutedtext")
