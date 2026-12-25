"""P5, Chapter 9, fig:cfl-check-kind. Four invented bands on a scale of strength, for a question."""

import math

from _p5_09 import FULL, Frame, W, axes, figure, page, say, says, strip

H = 2.75
BANDS = (("A", 455, 90000, 45), ("B", 290, 15, 25), ("C", 390, 3000, 40), ("D", 610, 12, 60))


@figure("p5-09-check-which-kind", size=(FULL, H), kind="spectrum",
        alt="Four invented bands, A to D, by wavelength and by strength on a scale of powers of ten. A stands at 455 nm with 90,000. B stands at 290 nm with 15. C stands at 390 nm with 3000, and the band belongs to a metal ion. D stands at 610 nm with 12, and the band belongs to a metal ion.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (220, 720), (0, 5.6), (1.7, 1.45, W - 0.4, 6.15))
    strip(c, f(400, 0)[0], f(700, 0)[0], 1.2, 1.45)
    axes(c, f, ys=range(6), y="height ε, L/(mol cm), each line ten times the last", yn=lambda k: ("1", "10", "100", "1000", "10,000", "100,000")[k])
    for k in range(1, 6):
        c.segment(f(220, k), f(720, k), color="mutedtext", width=0.3, dash="dotted")
    for nm in range(300, 701, 100):
        say(c, f(nm, 0)[0], 0.95, str(nm), pos="center", size="footnotesize")
    for name, nm, e, w in BANDS:
        top = math.log10(e)
        pts = [(v, top - 4 * math.log10(2) * ((v - nm) / w) ** 2) for v in [nm - 3 * w + 6 * w * j / 120 for j in range(121)]]
        c.path([f(a, b) for a, b in pts if b >= 0], color="ink", width=1.5)
        p = f(nm, top)
        words = name + (" (metal ion)" if name in "CD" else "")
        if name == "C":
            say(c, *f(nm - 24, top), words, pos="left")
        else:
            say(c, p[0], p[1] + 0.27, words, pos="center")
    say(c, 1.7, 0.4, "wavelength in nm", color="mutedtext")
    says(c, W - 0.3, 0.4, "invented")
