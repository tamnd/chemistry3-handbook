"""T1, Chapter 10, Section 5. A bedroom in two nights. The reader finds the fresh air of each one."""

from _t1_10 import FULL, GREY, IN, OUT, curve, figure, math, page, plot, words

H = 3.1


@figure("t1-10-check-backwards", size=(FULL, H), kind="graph",
        alt="The carbon dioxide in a bedroom in parts per million against the time from 0 to 8 hours, for two nights. Both begin at 420. The curve of night 1 climbs to 1940 after 3 hours and 2650 after 8 hours and bends toward a dashed line at 2820. The curve of night 2 stands at 820 after about two hours and stays there.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 10.6, 6.6), (0, 8.2), (0, 3050), range(9), (0, 420, 820, 1500, 2000, 2820), "Time, h", "Carbon dioxide, ppm", grid=True)
    c.segment(at(0, 2820), at(8.2, 2820), color=GREY, width=1.1, dash="dashed")
    c.segment(at(0, 820), at(8.2, 820), color=GREY, width=0.9, dash="dashed")
    curve(c, at, lambda t: 420 + 2400 * (1 - math.exp(-t / 3)), 0, 8, OUT)
    curve(c, at, lambda t: 420 + 400 * (1 - math.exp(-t / 0.5)), 0, 8, IN)
    words(c, 10.95, at(0, 2600)[1], "night 1", pos="right", colour=OUT)
    words(c, 10.95, at(0, 820)[1], "night 2", pos="right", colour=IN)
