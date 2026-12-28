"""T4, Chapter 4, Section 3. The window of temperature and pressure with four closed sides. The still picture of a moving figure."""

from _t4_04 import FAR, FAST, FULL, GREY, RIGHT, STEEL, figure, needs, page, plot, poly, tint, words

H = 3.2
COLD, HOT, TOP, WANT = 400, 530, 300, 15


@figure("t4-04-operating-window", size=(FULL, H), kind="graph",
        alt="A map with the temperature from 300 to 600 degrees Celsius to the right and the pressure from 0 to 400 bar upwards. A green field is left over between four sides: on the left below 400 degrees the reaction is too slow, on the right above 530 degrees the catalyst suffers, above 300 bar steel and work cost too much, and below a rising curve there is less than 15 percent of ammonia at equilibrium.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 9.6, 7.1), (300, 600), (0, 400), (300, 350, 400, 450, 500, 550, 600), (0, 100, 200, 300, 400), "temperature, °C", "pressure, bar", grid=True)
    edge = [(t, needs(WANT, t)) for t in range(COLD, HOT + 1, 5)]
    c.path([at(*p) for p in (*edge, (HOT, TOP), (COLD, TOP))], closed=True, color=RIGHT, width=2.2, fill=tint(RIGHT, 0.75))
    poly(c, at, [(t, needs(WANT, t)) for t in range(300, 571, 5)], FAR, width=1.3, dash="dashed")
    c.segment(at(COLD, 0), at(COLD, 400), color=FAST, width=1.3, dash="dashed")
    c.segment(at(HOT, 0), at(HOT, 400), color=GREY, width=1.3, dash="dashed")
    c.segment(at(300, TOP), at(600, TOP), color=STEEL, width=1.3, dash="dashed")
    words(c, *at(451, 215), ["here a plant", "can work"], colour=RIGHT)
    words(c, *at(350, 190), ["too slow"], colour=FAST)
    words(c, *at(465, 350), "too much steel and work", colour=STEEL)
    words(c, *at(472, 38), "too little ammonia", colour=FAR)
    words(c, 9.95, 5.0, ["too hot for", "the catalyst"], pos="right", colour=GREY)
    words(c, 9.95, 3.2, ["Lower side:", "15 percent of", "ammonia at", "equilibrium"], pos="right", colour=FAR)
    words(c, 13.3, 7.65, "the numbers of the sides are our own", pos="left", colour="mutedtext")
