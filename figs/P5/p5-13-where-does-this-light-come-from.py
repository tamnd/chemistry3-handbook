"""P5, Chapter 13, fig:sky-where-from. Three places of the spectrum, three heights, three pictures."""

from _p5_13 import BACK, BAND, BITE, COOL, FULL, WARM, Frame, base, co2, figure, math, page, photon, say, says, stop, tint, warm

H = 3.5


@figure("p5-13-where-does-this-light-come-from", size=(FULL, H), kind="three-views",
        alt="Three parts side by side. Left, the calculated heat light with a bite around 667, and three marks at 667, 727 and 900 per centimetre. In the middle, a column of air from 0 to 26 kilometres. The light at 900 starts at the ground with 288 kelvin, the one at 727 at 7 kilometres with 243 kelvin, and the one at 667 at 24 kilometres with 220 kelvin. Right, the molecules: at 900 nobody takes the light, at 727 a few, at 667 every one.")
def draw(c):
    page(c, FULL, H)
    marks = ((900, WARM, "$900$"), (727, "#7C3AED", "$727$"), (667, BITE, "$667$"))
    f = Frame(c, (540, 960), (0, 450), (0.4, 1.3, 5.0, 7.3))
    c.path([f(540 + k, warm(540 + k, stop(420, 540 + k - BAND)[1])) for k in range(0, 421, 2)], color="ink", width=1.4)
    c.path([f(540 + 10 * k, warm(540 + 10 * k, 288.15)) for k in range(43)], color="muted", width=0.7, dash="dashed")
    base(c, f, "cm⁻¹", (600, 700, 800, 900), over=0.2)
    say(c, 0.3, 8.35, "the light")
    say(c, 6.0, 8.35, "where it starts")
    say(c, 10.0, 8.35, "what happens there")
    y = lambda z: 1.3 + 6.0 * z / 26                                  # noqa: E731
    for k in range(13):
        c.polygon([(6.0, y(2 * k)), (9.2, y(2 * k)), (9.2, y(2 * k + 2)), (6.0, y(2 * k + 2))], color=None, fill=tint(COOL, 0.98 - 0.32 * math.exp(-2 * k / 8)), layer=BACK)
    c.segment((6.0, y(0)), (9.2, y(0)), width=2.0)
    say(c, 7.6, y(0) - 0.25, "ground", pos="center", size="footnotesize")
    c.arrow((9.2, y(0)), (9.2, y(26) + 0.3), width=0.8)
    for z in (0, 10, 20):
        c.tick((9.2, y(z)), (1, 0))
        say(c, 9.28, y(z), f"{z} km", size="footnotesize")
    for k, (nu, colour, name) in enumerate(marks):
        z, T = stop(420, nu - BAND)
        w = warm(nu, T)
        c.circle(f(nu, w), 0.09, color=colour, width=0.8, fill=colour)
        say(c, *(f(nu, w) + ((0.0, 0.3) if nu != 667 else (0.0, -0.3))), name, pos="center", color=colour, size="small")
        x = 6.45 + 0.75 * (2 - k)
        photon(c, (x, y(z) + 0.05), (x, y(26) + 0.42), colour, waves=max(2, round(6 * (1 - z / 26))), height=0.08)
        c.circle((x, y(z)), 0.08, color=colour, width=0.8, fill=colour)
        assert (round(z), round(T)) == {900: (0, 288), 727: (7, 243), 667: (24, 220)}[nu]
    for y0, colour, words, n in ((1.9, WARM, ("900: from the ground,", "288 K. No molecule", "takes it."), 0), (4.0, "#7C3AED", ("727: from 7 km, 243 K.", "Few molecules", "above take it."), 1), (6.6, BITE, ("667: from 24 km, 220 K.", "Below, everybody", "takes it."), 3)):
        for i, w in enumerate(words):
            say(c, 10.35, y0 + 0.4 - 0.4 * i, w, size="footnotesize", color=colour)
        for i in range(n):
            co2(c, 10.75 + 0.95 * i, y0 - 0.85, 0.8, 0.07)
    says(c, 13.2, 0.3, "calculated with the small model")
