"""P5, Chapter 13, fig:sky-three-lines. Two ratios of the lines of carbon monoxide against the temperature."""

from _p5_13 import BITE, COOL, FULL, WARM, Frame, base, figure, line_light, math, page, say, says

H = 2.9


@figure("p5-13-three-lines-one-temperature", size=(FULL, H), kind="graph",
        alt="Two curves that rise with the temperature from 4 to 60 kelvin, on an upright scale of factors of ten. The third line over the first starts at 0.4, crosses the other curve near 8 kelvin and reaches 151. The second over the first goes from 2 to 27. An upright dashed line at 15 kelvin meets them at 15.3 and at 38.4.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 60), (-0.5, 2.4), (1.3, 0.95, 12.8, 6.2))
    r = lambda j, T: line_light(j, T) / line_light(1, T)              # noqa: E731
    for j, colour, dash in ((2, COOL, "solid"), (3, WARM, "dashed")):
        pts = [f(4 + 0.5 * k, math.log10(r(j, 4 + 0.5 * k))) for k in range(113)]
        c.path([p for p in pts if p[1] >= 0.95], color=colour, width=1.6, dash=dash)
    c.segment(f(15, -0.5), f(15, 2.3), color=BITE, width=0.9, dash="dotted")
    for j, colour in ((2, COOL), (3, WARM)):
        c.circle(f(15, math.log10(r(j, 15))), 0.09, color=colour, width=0.8, fill=colour)
    assert (round(r(2, 15), 1), round(r(3, 15), 1)) == (15.3, 38.4)
    say(c, *(f(15, math.log10(15.3)) + (0.15, -0.27)), "15.3", color=COOL)
    say(c, *(f(15, math.log10(38.4)) + (-0.15, 0.2)), "38.4", color=WARM, pos="left")
    say(c, *(f(15, -0.3) + (0.12, 0)), "one cloud of 15 K", color=BITE)
    say(c, *(f(46, 1.18)), "second line : first line", color=COOL, pos="center")
    say(c, *(f(46, 2.35)), "third line : first line", color=WARM, pos="center")
    base(c, f, "temperature of the cloud, K", range(0, 61, 10))
    c.arrow(f(0, -0.5), f(0, 2.4) + (0, 0.25), width=0.8)
    for v in (1, 3, 10, 30, 100):
        c.tick(f(0, math.log10(v)), (1, 0))
        say(c, *(f(0, math.log10(v)) - (0.12, 0)), f"{v}", pos="left", size="footnotesize")
    say(c, 0.2, 6.95, "how many times as much light")
    says(c, 13.2, 6.95, "calculated for a thin cloud")
