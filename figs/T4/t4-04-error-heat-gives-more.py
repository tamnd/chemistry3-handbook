"""T4, Chapter 4, wrong ideas. The wrong curve and the right one."""

from _t4_04 import FAR, FULL, WRONG, cross, curve, figure, page, plot, share, words

H = 2.4


@figure("t4-04-error-heat-gives-more", size=(FULL, H), kind="graph",
        alt="Two small graphs of ammonia against temperature. Left, crossed out: a curve that rises with heat. Right: the ammonia at equilibrium at 200 bar, which falls from 61 percent at 300 degrees Celsius to 7 percent at 600.")
def way(c):
    page(c, FULL, H)
    left = plot(c, (1.0, 1.1, 5.8, 5.0), (300, 600), (0, 70), (), (), "hotter", "ammonia", drop=0.45)
    curve(c, left, lambda t: 7 + 54 * ((t - 300) / 300) ** 1.4, 300, 600, WRONG, width=2.0)
    cross(c, 3.4, 3.1, r=0.75, width=3.0)
    right = plot(c, (7.8, 1.1, 12.6, 5.0), (300, 600), (0, 70), (300, 400, 500, 600), (0, 20, 40, 60), "temperature, °C", "ammonia at equilibrium, percent", grid=True)
    curve(c, right, lambda t: share(t, 200), 300, 600, FAR, width=2.0)
    words(c, 12.6, 4.6, "model at 200 bar", pos="left", colour="mutedtext")
