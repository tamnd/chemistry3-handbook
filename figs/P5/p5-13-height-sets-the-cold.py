"""P5, Chapter 13, fig:sky-height-cold. The temperature of the standard atmosphere, with three last stops."""

from _p5_13 import BAND, BITE, FULL, WARM, Frame, base, day, figure, page, say, says, side, stop

H = 2.9


@figure("p5-13-height-sets-the-cold", size=(FULL, H), kind="graph",
        alt="The temperature to the right, the height upward. From the ground with 288 kelvin the line goes to the left up to 217 kelvin at 11 kilometres, then straight up to 20 kilometres, then slowly to the right. Three points: 900 at the ground, 727 at 7 kilometres and 243 kelvin, 667 at 24 kilometres and 220 kelvin.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (200, 300), (0, 32), (1.3, 0.95, 12.8, 6.2))
    c.path([f(day(0.25 * k)[0], 0.25 * k) for k in range(129)], color="ink", width=1.6)
    for nu, colour, words, off in ((900, WARM, "900: the ground, 288 K", (0.3, 0.55)), (727, "#7C3AED", "727: 7 km, 243 K", (0.25, 0.1)), (667, BITE, "667: 24 km, 220 K", (0.25, 0.0))):
        z, T = stop(420, nu - BAND)
        c.circle(f(T, z), 0.1, color=colour, width=0.8, fill=colour)
        say(c, *(f(T, z) + off), words, color=colour, pos="center" if nu == 900 else "right")
    say(c, *(f(259, 3.2)), "6.5 degrees for each km", pos="left", color="mutedtext", size="footnotesize")
    say(c, *(f(218, 15.5)), "one temperature", color="mutedtext", size="footnotesize")
    say(c, *(f(228, 30)), "warmer again: ozone catches light of the Sun", color="mutedtext", size="footnotesize")
    base(c, f, "temperature, K", range(200, 301, 20))
    side(c, f, "", (0, 10, 20, 30))
    say(c, 0.2, 6.95, "height, km")
    says(c, 13.2, 6.95, "calculated for a mean day")
