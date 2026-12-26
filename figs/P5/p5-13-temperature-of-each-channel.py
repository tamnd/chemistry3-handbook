"""P5, Chapter 13, fig:sky-strip-temperatures. The same strips as temperatures."""

from _p5_13 import BITE, FULL, Frame, base, figure, page, say, says, side, strips, thermometer

H = 2.4


@figure("p5-13-temperature-of-each-channel", size=(FULL, H), kind="spectrum",
        alt="Thirteen points on a scale from 210 to 290 kelvin. From 790 to 990 per centimetre and at 1130 they stand near 282 kelvin, the ground. At 1032 one point is lower, at 264, ozone. From 625 to 700 two points stand at 226 kelvin. The four points on the left are open.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (500, 1360), (210, 292), (1.3, 0.95, 12.8, 5.2))
    c.segment(f(500, 283), f(1360, 283), color="muted", width=0.6, dash="dashed")
    thermometer(c, f, strips("land"))
    say(c, *(f(770, 289) + (0, 0.05)), "the ground, 283 K", color="mutedtext")
    say(c, *(f(1032, 257)), "ozone", pos="center", color=BITE)
    say(c, *(f(705, 222)), "226 K: something high and cold", color=BITE)
    base(c, f, "wavenumber, cm⁻¹", range(500, 1301, 100))
    side(c, f, "", (220, 240, 260, 280))
    say(c, 0.2, 5.8, "temperature, K")
    says(c, 13.2, 5.8, "calculated from the strips, open: nothing measured")
