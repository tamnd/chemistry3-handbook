"""M3, Chapter 9, fig:lum-warm. The radiation of the sun and of a pane at 10 degrees, both with the height 1."""

import math

from _m3_09 import BACK, CRACK, GLASS, LINE, curve, page, plot, rainbow, rect, root, words

from chb.figlib import FULL, figure

H = 2.85
COLOURS = "real"
C2 = 14387.77                                               # hc/k in micrometres times kelvin


def black(w, t):
    """The radiation of a black face for each step of the wavelength, without the common factor."""
    return 1 / w**5 / math.expm1(C2 / (w * t))


def top(t):
    return 2897.77 / t


assert round(top(5772), 2) == 0.50 and round(top(283.15), 1) == 10.2
meet = root(lambda u: black(10**u, 5772) / black(top(5772), 5772) - black(10**u, 283.15) / black(top(283.15), 283.15), -0.2, 0.95)
assert black(10**meet, 283.15) / black(top(283.15), 283.15) < 0.05


@figure("m3-09-warm-pane-sends-light", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two humps against the wavelength on a scale of powers of ten from 0.2 to 50 micrometres. The hump of the sun has its top at 0.50 micrometres, in the band of visible light. The hump of a pane at 10 degrees has its top "
            "at 10 micrometres. They hardly meet, near 4 micrometres. Below, a bar says that glass is clear up to about 3 micrometres and black beyond about 5.")
def warm(c):
    page(c, FULL, H)
    lo, hi = math.log10(0.2), math.log10(50)
    at = plot(c, (0.9, 1.85, 12.6, 6.0), (lo, hi), (0, 1.08), [math.log10(v) for v in (0.2, 0.5, 1, 2, 5, 10, 20, 50)], (), "wavelength in µm", "radiation, each hump with its own scale",
              tick=lambda u: f"{10**u:.1f}" if u < -0.01 else f"{10**u:.0f}", drop=1.5)
    rainbow(c, lambda nm: at(math.log10(nm / 1000), 0)[0], 1.85, 6.0, pale=0.5)
    for t, ink in ((5772, "#B45309"), (283.15, CRACK)):
        f = lambda u, t=t: black(10**u, t) / black(top(t), t)
        curve(c, at, f, lo, hi, colour=ink, width=2.0, n=240)
    words(c, at(math.log10(0.98), 0)[0], 5.3, ["the sun,", "5,772 K"], pos="right", gap=0, colour="#B45309")
    words(c, at(math.log10(17.5), 0)[0], 5.3, ["a pane", "at 10 °C"], pos="right", gap=0, colour=CRACK)
    a, b, d = at(math.log10(3), 0)[0], at(math.log10(5), 0)[0], 0.6
    rect(c, 0.9, d, a, d + 0.45, colour="#5B8FA3", width=0.9, fill=GLASS, layer=BACK)
    rect(c, b, d, 12.6, d + 0.45, colour=LINE, width=0.9, fill="#374151", layer=BACK)
    c.polygon([(a, d), (b, d), (b, d + 0.45), (a, d + 0.45)], color="#5B8FA3", width=0.9, fill="#8DA6B0", layer=BACK)
    words(c, (0.9 + a) / 2, d + 0.225, "glass is clear")
    c.text(((b + 12.6) / 2, d + 0.225), r"\strut glass is black", color="#FFFFFF")
