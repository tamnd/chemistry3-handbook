"""F1, Chapter 10, fig:wav-add-as-arrows. Two waves of the amplitudes 3 and 2, with 60 degrees between them, and their sum."""

import cmath
import math

from _f1_10 import FIRST, HEAVY, SECOND, SUM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, B = 3 + 0j, 2 * cmath.exp(1j * math.pi / 3)
T = A + B
assert round(abs(T), 2) == 4.36 and round(math.degrees(cmath.phase(T)), 1) == 23.4


@figure("f1-10-add-as-arrows", size=(FULL, 2.6), kind="graph",
        alt="Left: an arrow of the length 3 to the right, an arrow of the length 2 from its tip at 60 degrees, and the long arrow of the sum, "
            "4.36 at 23.4 degrees. Right: the two waves and the sum against the angle. The crest of the sum comes 23.4 degrees before the crest of "
            "the wave 3.")
def add_as_arrows(c):
    u, y0 = 1.15, 1.3
    c.path([(-0.2, y0), (5.3, y0)], width=0.6, arrow="->")
    c.arrow((0, y0), (3 * u, y0), color=FIRST, width=HEAVY)
    tip = (T.real * u, y0 + T.imag * u)
    c.arrow((3 * u, y0), tip, color=SECOND, width=HEAVY, dash="dashed")
    c.arrow((0, y0), tip, color=SUM, width=HEAVY + 0.5)
    c.text((1.5 * u, y0), "3", pos="below", gap=4, color=FIRST)
    c.text((3.5 * u, y0 + 0.87 * u), "2", pos="below right", gap=3, color=SECOND)
    c.text((1.9 * u, y0 + 0.9 * u), "4.36", pos="above left", gap=2, color=SUM)
    c.text((1.0 * u, y0 + 0.17 * u), "23.4°", pos="right", gap=2)
    c.text((3.25 * u, y0 + 0.18), "60°", pos="right", gap=2)
    c.text((2.4, 4.75), "(a) the arrows at the start", pos="center", gap=0)
    f = ph.Frame(c, (0, 720), (-5, 5), box=(7.0, 0, 13.6, 4.2))
    f.axes("", "s", "", "", xticks=(0, 180, 360, 540, 720), xticklabels=("0", "", "360°", "", "720°"), yticks=(-4, -2, 0, 2, 4), xat=-5)
    for z, colour, width, dash in ((A, FIRST, 1.2, "solid"), (B, SECOND, 1.2, "dashed"), (T, SUM, 2.1, "solid")):
        c.curve(f.fn(lambda a, z=z: (z * cmath.exp(1j * math.radians(a))).real, n=240), color=colour, width=width, dash=dash)
    c.label(f(720, -5), r"2\pi\nu t", pos="above right", gap=3)
    c.text((10.6, 4.75), "(b) the waves", pos="center", gap=0)
    c.view(-0.4, 14.6, -0.6, 5.0)
