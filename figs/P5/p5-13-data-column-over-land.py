"""P5, Chapter 13, fig:sky-data-land. The strips of two places as temperatures, with the names of what one sees."""

from _p5_13 import BITE, COOL, FULL, WARM, Frame, base, figure, page, say, says, side, strips, thermometer

H = 2.9


@figure("p5-13-data-column-over-land", size=(FULL, H), kind="spectrum",
        alt="Two rows of thirteen points against the wavenumber. The upper one, Russia, stands at 283 kelvin in the window and falls to 226 at 641 and 678. The lower one, Canada, stands at 247 and falls to 209. In both rows one point at 1032 is lower, ozone, and the points at the right end are a little lower, water, methane and nitrous oxide.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (500, 1360), (200, 297), (1.3, 0.95, 12.8, 6.2))
    for place, colour in (("land", WARM), ("cold", COOL)):
        thermometer(c, f, strips(place), colour)
    say(c, *(f(1345, 288)), "Russia", pos="left", color=WARM)
    say(c, *(f(1345, 234)), "Canada", pos="left", color=COOL)
    say(c, *(f(880, 291)), "the ground", pos="center", size="footnotesize")
    say(c, *(f(1032, 257)), "ozone", pos="center", size="footnotesize")
    say(c, *(f(1032, 227)), "ozone", pos="center", size="footnotesize")
    say(c, *(f(730, 218)), "carbon dioxide", size="footnotesize", color=BITE)
    say(c, *(f(1345, 263)), "water, methane,", pos="left", size="footnotesize")
    say(c, *(f(1345, 256)), "nitrous oxide", pos="left", size="footnotesize")
    say(c, *(f(512, 286)), "water, carbon dioxide", size="footnotesize")
    base(c, f, "wavenumber, cm⁻¹", range(500, 1301, 100))
    side(c, f, "", (200, 220, 240, 260, 280))
    say(c, 0.2, 6.9, "temperature, K")
    says(c, 13.2, 6.9, "calculated from the strips, open: nothing measured")
