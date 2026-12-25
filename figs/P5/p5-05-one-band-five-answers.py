"""P5, Chapter 5, fig:hcl-five. One band, and the five things that it tells."""

from _p5_05 import FULL, GREY, LIGHT, MARKED, SHARE37, Frame, base, curve, figure, hcl, measured_places, merged, page, say, says

H = 3.5


@figure("p5-05-one-band-five-answers", size=(FULL, H), kind="spectrum",
        alt="The band of hydrogen chloride with its twin teeth. Five signs point at it. One, the middle at 2886: how stiff the bond is. Two, the distance of two teeth: how long the bond is. Three, the small twin beside a tooth: which isotopes there are. Four, the shape of the hills: how warm the gas is. Five, the hole without a needle: the dipole swings along the axis.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (2640, 3110), (0, 1), (0.6, 1.3, 12.8, 5.0))
    lines = merged((hcl(), 1.0), (hcl(298, 1), SHARE37))
    curve(c, lines, f, 2640, 3100, 1.2, steps=4000, line_width=0.9)
    base(c, f, "place, cm⁻¹", range(2700, 3051, 50))
    at = measured_places()

    def sign(x, y, number, head, words, to, pos="center"):
        c.circle((x, y), 0.24, color=MARKED, width=1.2, fill="white")
        say(c, x, y, number, pos="center", color=MARKED)
        say(c, x + 0.35, y + 0.18, head, color=MARKED)
        say(c, x + 0.35, y - 0.24, words)
        if to:
            c.arrow((to[0], y - 0.5 if to[1] < y else y + 0.5), to, color=GREY, width=0.9)
    sign(0.6, 8.35, "4", "the shape of the hills", "how warm the gas is", None)
    sign(5.0, 8.35, "1", "the middle", "how stiff the bond is", None)
    sign(9.1, 8.35, "2", "distance of two teeth", "how long the bond is", None)
    sign(0.6, 6.95, "5", "a hole, no needle", "the dipole swings along", None)
    sign(9.1, 6.95, "3", "a small twin", "which isotopes", None)
    m = f(LIGHT[0], 0)[0]
    c.segment((m, f(0, 0)[1]), (m, 7.7), color=GREY, width=0.9, dash="dotted")
    say(c, m + 0.1, 6.1, "1", color=MARKED)
    a, b = f(at["R", 4], 0)[0], f(at["R", 5], 0)[0]
    y = f(0, 0.93)[1]
    c.arrow((a, y), (b, y), color=MARKED, width=1.2, both=True)
    say(c, (a + b) / 2, y + 0.25, "2", pos="center", color=MARKED)
    t = f(at["R", 6] - 2.29, 0.16)
    c.arrow(t + (-0.12, 1.55), t + (0, 0.05), color=MARKED, width=1.1)
    say(c, *(t + (-0.12, 1.78)), "3", pos="center", color=MARKED)
    c.path([f(p, h + 0.09) for p, h in ((2705, 0.13), (2745, 0.36), (2785, 0.62), (2820, 0.72), (2850, 0.62))], color=MARKED, width=1.2, dash="dashed")
    say(c, *(f(2745, 0.62)), "4", pos="center", color=MARKED)
    c.arrow((5.2, 5.6), (m - 0.12, f(0, 0.06)[1]), color=MARKED, width=1.1)
    say(c, 5.1, 5.85, "5", pos="center", color=MARKED)
    says(c, 0.6, 0.35, "calculated for 298 K", pos="right")
