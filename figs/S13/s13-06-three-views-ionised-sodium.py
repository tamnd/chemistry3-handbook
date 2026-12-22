"""S13, Chapter 6, fig:tea-three-views-ionised-sodium. One sodium atom loses one electron, in three views."""

import math

from _s13 import ELECTRON, electron
from _s13_06 import HC, PRICES, core, crowd

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

ONE = PRICES["Na"][0]
assert round(HC / ONE) == 241


@figure("s13-06-three-views-ionised-sodium", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="One event in three views. What you see: light that the eye cannot see goes through a closed tube with a thin vapour, "
            "and the needle of a meter moves. What the particles do: an atom with 11 plus in the nucleus and 11 electrons becomes "
            "an ion with 10 electrons, and one electron is far away. What the symbols say: Na gives Na plus and an electron, and "
            "the first price is 5.139 electronvolts.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    see.rounded_rect(2.6, 4.6, 8.8, 7.4, 0.9, color="ink", width=1.0, fill=tint("#CA8A04", 0.86))
    for y in (5.0, 7.0):
        see.segment((4.0, y), (7.6, y), color="ink", width=2.0)
    xs = [0.5 + 0.05 * k for k in range(0, 43)]
    for dy in (-0.45, 0.45):
        see.path([(x, 6.0 + dy + 0.16 * math.sin(2 * math.pi * x / 0.42)) for x in xs], color="#6D28D9", width=0.9, arrow="->")
    see.text((1.5, 7.5), "light", pos="center", color="#6D28D9", size="footnotesize")
    see.text((5.8, 6.0), "thin vapour", pos="center", size="footnotesize")
    see.segment((5.8, 5.0), (5.8, 3.4), color="ink", width=0.8)
    see.circle((5.8, 2.3), 1.1, color="ink", width=1.0)
    see.arrow((5.8, 1.7), (6.5, 2.9), color="ink", width=1.1)
    see.text((5.8, 0.75), "a current flows", pos="center", size="footnotesize")
    crowd(do, 2.6, 7.0, 11, 1.7, hole=0.82, r=0.17)
    core(do, 2.6, 7.0, 11, r=0.52)
    do.text((4.6, 7.0), "11 electrons", pos="right", size="footnotesize")
    do.arrow((2.6, 5.0), (2.6, 4.2), color="ink", width=1.0)
    crowd(do, 2.6, 2.4, 10, 1.55, hole=0.82, r=0.17)
    core(do, 2.6, 2.4, 11, r=0.52)
    electron(do, 8.9, 2.4, 0.2)
    do.arrow((4.5, 2.4), (8.4, 2.4), color=ELECTRON, width=1.1)
    do.text((6.4, 3.0), "far away", pos="center", size="footnotesize", color=ELECTRON)
    do.text((4.4, 1.0), "10 electrons", pos="right", size="footnotesize")
    symbols.label((5, 6.9), r"\mathrm{Na(g) \to Na^+(g) + e^-}", pos="center", size="footnotesize")
    symbols.label((5, 4.9), rf"E_1 = {ONE:.3f}\ \mathrm{{eV}}", pos="center", size="footnotesize")
    symbols.label((5, 2.9), r"0 = (+1) + (-1)", pos="center", size="footnotesize")
    symbols.text((5, 1.9), "the charges", pos="center", size="footnotesize", color="mutedtext")
