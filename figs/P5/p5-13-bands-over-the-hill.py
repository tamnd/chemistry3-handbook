"""P5, Chapter 13, fig:sky-bands-over-hill. The light of a body of 288 K, and the places of the bands under it."""

from _p5_13 import BACK, BITE, COOL, FULL, RIGHT, SHAKE, WARM, Frame, base, figure, page, say, says, tint, warm

H = 3.2


@figure("p5-13-bands-over-the-hill", size=(FULL, H), kind="spectrum",
        alt="Above, the hill of a body of 288 kelvin from 0 to 2600 per centimetre, with its top at 565 and nearly nothing beyond 2000. Below, rows of bars. Water: from 0 to 550 and from 1350 to 1900. Carbon dioxide: around 667 and around 2349. Ozone: around 1042. Methane: around 1306. A pale upright strip from 800 to 1250 is the window, in which only ozone has a bar.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 2600), (0, 450), (2.6, 4.1, 12.9, 7.1))
    g = Frame(c, (0, 2600), (0, 4), (2.6, 1.25, 12.9, 3.75))
    a, b = f(800, 0)[0], f(1250, 0)[0]
    c.polygon([(a, 1.25), (b, 1.25), (b, 7.1), (a, 7.1)], color=None, fill=tint(RIGHT, 0.88), layer=BACK)
    c.path([f(10 * k, warm(10 * k, 288)) for k in range(1, 261)], color=WARM, width=1.6)
    c.segment(f(0, 0), f(2600, 0), width=0.8)
    say(c, (a + b) / 2, 7.35, "the window", pos="center", color=RIGHT)
    say(c, 0.2, 7.0, "light of a body")
    say(c, 0.2, 6.55, "of 288 K")
    for k, (name, colour, bars) in enumerate((("water", COOL, ((0, 550), (1350, 1900))), ("carbon dioxide", BITE, ((590, 745), (2290, 2390))),
                                              ("ozone", SHAKE, ((985, 1070),)), ("methane", "#374151", ((1230, 1370),)))):
        y = 3.4 - 0.6 * k
        say(c, 0.2, y, name, color=colour)
        c.segment((2.6, y), (12.9, y), color="light", width=0.5)
        for p, q in bars:
            u, v = g(p, 0)[0], g(q, 0)[0]
            c.polygon([(u, y - 0.17), (v, y - 0.17), (v, y + 0.17), (u, y + 0.17)], color=colour, width=0.8, fill=tint(colour, 0.45))
    base(c, g, "wavenumber, cm⁻¹", range(0, 2401, 400))
    says(c, 0.2, 0.35, "calculated above, drawn below", pos="right")
