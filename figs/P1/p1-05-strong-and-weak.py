"""P1, Chapter 5, fig:lin-strong-and-weak. The packets of the two lamps of fig:lin-photoelectric-setup as bars: many small
ones and a few large ones, beside the price for leaving the sodium of millikan1917 (683 nm, 1.82 eV)."""

from _p1_05 import HC, colour

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

PRICE, RED, VIOLET = HC / 683, HC / 720, HC / 400
assert (round(PRICE, 2), round(RED, 2), round(VIOLET, 2)) == (1.82, 1.72, 3.10)
assert round(VIOLET - PRICE, 2) == 1.28


@figure("p1-05-strong-and-weak", size=(FULL, 2.3), kind="graph",
        alt="Bars that show the energy of single packets, on a scale from 0 to 3.5 electronvolts. On the left are sixteen "
            "red bars, each 1.72 electronvolts high. A dashed line at 1.82 electronvolts, the price for leaving the metal, "
            "runs above all of them. On the right are three violet bars, each 3.10 electronvolts high. They rise above the "
            "line by 1.28 electronvolts.")
def strong_and_weak(c):
    f = ph.Frame(c, (0, 11.6), (0, 3.5), box=(0.9, 0, 12.5, 4.0))
    c.segment(f(0, 0), f(11.6, 0), color="ink", width=0.8)
    c.segment(f(0, 0), f(0, 3.5), color="ink", width=0.8)
    for t in (0, 1, 2, 3):
        c.segment(f(0, t), (f(0, t)[0] - 0.1, f(0, t)[1]), color="ink", width=0.7)
        c.text((f(0, t)[0] - 0.1, f(0, t)[1]), str(t), pos="left", gap=3, size="footnotesize")
    c.text((0.35, 4.35), "energy of one packet in eV", pos="right", gap=0, size="footnotesize")
    red, violet = colour(690), colour(410)
    for i in range(16):
        x = 0.3 + 0.4 * i
        c.polygon([f(x, 0), f(x + 0.26, 0), f(x + 0.26, RED), f(x, RED)], color="ink", width=0.4, fill=red)
    for i in range(3):
        x = 8.0 + 0.8 * i
        c.polygon([f(x, 0), f(x + 0.26, 0), f(x + 0.26, PRICE), f(x, PRICE)], color="ink", width=0.4, fill=violet)
        c.polygon([f(x, PRICE), f(x + 0.26, PRICE), f(x + 0.26, VIOLET), f(x, VIOLET)], color="ink", width=0.4,
                  fill=tint(violet, 0.55))
    c.segment(f(0, PRICE), f(11.6, PRICE), color="ink", dash="dashed", width=1.0)
    c.text(f(3.4, PRICE), "the price for leaving the metal, 1.82 eV", pos="above", gap=4, size="footnotesize")
    c.text(f(10.0, (PRICE + VIOLET) / 2), "the electron", pos="above right", gap=0, size="footnotesize")
    c.text(f(10.0, (PRICE + VIOLET) / 2), "keeps this part", pos="below right", gap=0, size="footnotesize")
    c.text(f(3.4, 0), "strong lamp, 720 nm: many packets of 1.72 eV", pos="below", gap=6, size="footnotesize")
    c.text(f(9.6, 0), "weak lamp, 400 nm: few, of 3.10 eV", pos="below", gap=6, size="footnotesize")
