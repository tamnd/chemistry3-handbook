"""F6, Chapter 7, fig:krl-sulfur. Two weights of sulfur vapour, and the same numbers as bricks of 32."""

from _f6_07 import FULL, GREY, INK, INKS, SOURCE, box, dot, figure, math, page, say, tint


assert 192 / 32 == 6 and 64 / 32 == 2


@figure("f6-07-sulfur-by-heat", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="On the left a graph. Across, the temperature of the vapour; up, the weight of the molecule from 0 to 200. A blue dot at "
            "192 stands under 1000 degrees Celsius and a blue dot at 64 over it, and a grey dashed line goes from one to the other. "
            "On the right two towers of bricks of 32: six bricks are 192, two bricks are 64.")
def sulfur_by_heat(c):
    page(c, FULL, 2.6)
    X0, X1, Y0 = 1.3, 7.2, 1.25
    Y = lambda m: Y0 + 0.0235 * m
    for m in range(0, 201, 32):
        c.segment((X0, Y(m)), (X1, Y(m)), color=tint(GREY, 0.75), width=0.6)
        say(c, X0 - 0.15, Y(m), str(m), pos="left", color=GREY)
    c.path([(X0, Y(208)), (X0, Y(0)), (X1 + 0.1, Y(0))], color=GREY, width=1.2)
    m = 4.25
    c.segment((m, Y(0)), (m, Y(205)), color=GREY, width=0.8, dash="dotted")
    say(c, m, Y0 - 0.35, "1000 °C".replace("°", r"$^\circ$"), color=GREY)
    say(c, 2.7, Y0 - 0.35, "cooler", color=GREY)
    say(c, 5.8, Y0 - 0.35, "hotter", color=GREY)
    line = [(2.6 + 3.1 * k / 40, Y(128 + 64 * math.cos(math.pi * k / 40))) for k in range(41)]
    c.path(line, color=GREY, width=1.6, dash="dashed")
    dot(c, 2.6, Y(192), r=0.13)
    dot(c, 5.7, Y(64), r=0.13)
    say(c, 4.55, Y(140), "a guess, not measured", pos="right", color=GREY)
    say(c, 2.6, Y(192) - 0.4, "192", color=SOURCE)
    say(c, 5.7, Y(64) - 0.38, "64", color=SOURCE)
    say(c, 0.05, Y(208) + 0.38, "weight of the molecule", pos="right", color=GREY)
    say(c, 4.25, 0.32, "heat of the vapour", color=GREY)
    for x, n in ((9.4, 6), (12.0, 2)):
        for k in range(n):
            box(c, x - 0.6, Y(32 * k), x + 0.6, Y(32 * (k + 1)), tint(INKS["S"], 0.6), INKS["S"], 1.1)
            say(c, x, Y(32 * k + 16), "32")
        say(c, x, Y0 - 0.35, f"{n} bricks", color=INK)
        say(c, x, Y(32 * n) + 0.25, str(32 * n), color=SOURCE)
    c.segment((8.3, Y0), (13.1, Y0), color=GREY, width=1.1)
