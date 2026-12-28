"""P8, Chapter 9: how the pull of a stretched liquid goes away, with equal steps upwards for equal factors."""

from _p8_09 import EDGE, FULL, dot, figure, math, page, plot, says

POINTS = {0.05: 71, 0.2: 49, 0.4: 29, 0.6: 18, 0.8: 11, 1.2: 4.0}
assert all(abs(math.log(g / (80 * math.exp(-t / 0.4)))) < 0.03 for t, g in POINTS.items())


@figure("p8-09-problem-time-to-forget", size=(0.95 * FULL, 2.9), kind="graph",
        alt="The pull divided by the stretch, in pascals and with equal steps for equal factors, against the time in seconds. Six points: 71 at 0.05 seconds, "
            "49 at 0.2, 29 at 0.4, 18 at 0.6, 11 at 0.8 and 4 at 1.2.")
def forget(c):
    page(c, 0.95 * FULL, 2.9)
    at = plot(c, (1.3, 1.45, 12.3, 6.6), (0, 1.4), (2, 100), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), (2, 5, 10, 20, 50, 100), "time, s", "pull divided by stretch, Pa",
              grid=True, logy=True)
    for t, g in POINTS.items():
        dot(c, at(t, g), "invented", EDGE, r=3.2)
    says(c, 12.7, 0.25, "invented points")
