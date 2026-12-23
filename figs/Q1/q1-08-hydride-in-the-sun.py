"""Q1, Chapter 8, fig:hli-hydride-in-the-sun. How strongly the hydride ion takes in light, by the formula for a loosely held electron."""

from _q1_08 import EH, INK, KINETIC, NEAR, area, frame, light, lowest, math, page, text

from chb.figlib import figure

COLOURS = "real"
H = 2.9
HOLD = 0.754                                                      # eV, what the second electron needs
HC = 1239.842                                                     # eV nm


def strength(w):
    """k^3/(k^2 + g^2)^3 at the wavelength w in nm."""
    free = 2 * (HC / w - HOLD) / EH
    return 0.0 if free <= 0 else free ** 1.5 / (free + 2 * HOLD / EH) ** 3


TOP = lowest(lambda w: -strength(w), 500, 1200)
END = HC / HOLD
assert round(TOP) == 822 and round(END) == 1644


@figure("q1-08-hydride-in-the-sun", size=(NEAR, H), kind="spectrum",
        alt="How strongly the ion takes in light against the wavelength from 200 to 2000 nanometres. The curve rises through the band of visible colours, 400 to 700, has its top near 820 and falls to zero at 1644.")
def sun(c):
    page(c, NEAR, H)
    f = frame(c, (200, 2000), (0, 1.1), (0.95, 0.95, 11.3, 6.35))
    f.axes(r"\lambda", r"\mathrm{takes\ light\ in,\ highest} = 1", "nm", "", xticks=(400, 700, 1000, 1300, 1600, 1900), yticks=(0, 0.5, 1), grid=False, over=0.3)
    top = strength(TOP)
    g = lambda w: strength(w) / top
    for w in range(400, 700, 4):
        area(c, f, [(w, 0), (w + 4.6, 0), (w + 4.6, g(w + 4.6)), (w, g(w))], light(w + 2), 0.25)
    f.curve(g, 200, END, color=INK, width=2.0, n=400)
    c.point(f(TOP, 1), r=2.6, color=INK)
    text(c, *f(TOP, 1), f"{TOP:.0f} nm", INK, "above right", gap=2)
    c.point(f(END, 0), r=2.6, color=KINETIC)
    text(c, *f(END, 0.02), f"end: {END:.0f} nm", KINETIC, "above right", gap=5)
    text(c, *f(550, 0.2), "what we see", INK, "center", halo=True)
