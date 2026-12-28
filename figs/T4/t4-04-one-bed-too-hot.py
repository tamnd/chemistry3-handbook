"""T4, Chapter 4, Section 6. The same gas in one bed only: it runs into the line of equilibrium."""

from _t4_04 import BAR, FAR, FAST, FULL, beds, figure, mark, page, plot, poly, rests, words

H = 2.7


@figure("t4-04-one-bed-too-hot", size=(FULL, H), kind="graph",
        alt="A graph of the ammonia in percent against the temperature. The gas starts at 400 degrees Celsius with 3 percent of ammonia and warms itself along a rising line. At 535 degrees and 11.5 percent the line meets the falling line of equilibrium, and there it stops, however long the bed is.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.2, 10.4, 5.7), (380, 640), (0, 25), (400, 450, 500, 550, 600), (0, 5, 10, 15, 20, 25), "temperature, °C", "ammonia, percent", grid=True)
    poly(c, at, [(rests(4.9 + 0.35 * k, BAR), 4.9 + 0.35 * k) for k in range(58)], FAR, width=2.0)
    t0, y0, t1, y1 = beds(starts=(400,), gap=0)[0]
    assert (round(t1), round(y1, 1)) == (535, 11.5)
    poly(c, at, [(t0, y0), (t1, y1)], FAST, width=2.4)
    mark(c, *at(t0, y0), FAST)
    mark(c, *at(t1, y1), FAST, r=0.11)
    x, y = at(t1, y1)
    words(c, x + 0.35, y + 0.55, ["The end: 11.5 percent", "at 535 °C."], pos="right", colour=FAST)
    words(c, *at(452, 4.3), "one long bed", pos="right", colour=FAST)
    words(c, *at(468, 21.5), "line of equilibrium", pos="right", colour=FAR)
    words(c, 13.3, 6.25, "model at 200 bar", pos="left", colour="mutedtext")
