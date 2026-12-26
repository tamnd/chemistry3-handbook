"""T1, Chapter 10, Section 5. Our model of a classroom: 45 minutes with closed windows, then with open ones."""

from _t1_10 import FULL, GREY, IN, OUT, curve, dot, figure, math, page, plot, words

H = 3.2


def closed(t):
    return 420 + 11250 * (1 - math.exp(-t / 270))


TOP = closed(45)


def opened(t):
    return 920 + (TOP - 920) * math.exp(-(t - 45) / 12)


assert abs(TOP - 2147) < 1


@figure("t1-10-classroom", size=(FULL, H), kind="graph",
        alt="The carbon dioxide in a classroom in parts per million against the time from 0 to 90 minutes. With closed windows it climbs nearly on a straight line from 420 to about 2150 after 45 minutes. A dashed line goes on to 3600 at 90 minutes. With open windows the curve falls quickly from 2150 and bends toward 920. A thin line at 420 marks the air outside.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 10.3, 6.8), (0, 92), (0, 3800), range(0, 91, 15), range(0, 3001, 1000), "Time, min", "Carbon dioxide, ppm", grid=True)
    c.segment(at(0, 420), at(92, 420), color=GREY, width=1.0)
    c.segment(at(45, 0), at(45, 3700), color="muted", width=0.7, dash="dashed")
    curve(c, at, closed, 0, 45, OUT)
    curve(c, at, closed, 45, 90, OUT, width=1.2, dash="dashed")
    curve(c, at, opened, 45, 90, IN)
    dot(c, at(45, TOP), OUT)
    words(c, at(43.5, 0)[0], at(0, 2350)[1], "2150 ppm", pos="left", colour=OUT)
    words(c, at(22, 0)[0], at(0, 3400)[1], "windows closed", colour=OUT)
    words(c, at(47, 0)[0], at(0, 3400)[1], "windows open", pos="right", colour=IN)
    words(c, 10.7, at(0, 3580)[1], "still closed", pos="right", colour=OUT)
    words(c, 10.7, at(0, 950)[1], "goes to 920", pos="right", colour=IN)
    words(c, 10.7, at(0, 420)[1], "outside", pos="right", colour=GREY)
