"""T1, Chapter 10, Section 5. The content of a tank on a roof during one day. Each slope is a flow."""

from _t1_10 import FULL, GREY, IN, OUT, WATER, figure, page, plot, poly, words

H = 3.2
DAY = [(0, 700), (7, 700), (8, 400), (9, 350), (11, 350), (13, 200), (15, 1000), (18, 950), (21, 700), (24, 700)]
assert DAY[1][1] - DAY[2][1] == 300 and DAY[6][1] - DAY[5][1] == 800 and max(v for _, v in DAY) == 1000


@figure("t1-10-slope-tells-the-flow", size=(FULL, H), kind="graph",
        alt="The content of a water tank in litres against the time of day. It stays at 700 until 7 o'clock and falls to 400 by 8 o'clock and to 350 by 9. It is flat until 11 and falls to 200 by 13 o'clock. Then it climbs to 1000 by 15 o'clock, falls slowly to 950 by 18 and to 700 by 21 o'clock, and stays there.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 12.6, 6.8), (0, 24.3), (0, 1080), range(0, 25, 3), (0, 200, 400, 600, 800, 1000), "Time of day, h", "Content, L", grid=True)
    poly(c, at, DAY, WATER, width=1.8)
    words(c, at(7.9, 0)[0], at(0, 620)[1], ["300 L less", "in one hour"], pos="right", colour=OUT)
    words(c, at(13.5, 0)[0], at(0, 880)[1], ["800 L more", "in two hours"], pos="left", colour=IN)
    words(c, at(19.8, 0)[0], at(0, 900)[1], "250 L less", pos="right", colour=OUT)
    words(c, at(10, 0)[0], at(0, 275)[1], "flat", colour=GREY)
