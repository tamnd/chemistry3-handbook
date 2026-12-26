"""I2, Chapter 8, fig:mlo-three-views. Chromium hexacarbonyl: crystals in closed glass, one molecule, and the formula."""

import math

from _i2_01 import crystals
from _i2_08 import AIMS, DISC, GREY, seen, tint
from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("i2-08-three-views-chromium-carbonyl", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of chromium hexacarbonyl. What you see: white crystals in a closed glass tube. What the particles do: one chromium atom with six carbon atoms round it and an oxygen "
            "atom behind each. What the symbols say: C r, C O six times, and the two distances, chromium to carbon 191 to 192 pm and carbon to oxygen 114 pm.")
def three_views_chromium_carbonyl(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    crystals(see, 2.6, 7.4, 3.0, 16, "#F1F5F9", seed=4, s=0.55)
    see.path([(2.0, 7.6), (2.0, 2.6), (2.5, 2.1), (7.5, 2.1), (8.0, 2.6), (8.0, 7.6)], width=1.3)
    see.rounded_rect(1.7, 7.6, 8.3, 8.4, 0.15, color="ink", width=1.2, fill=tint(GREY, 0.7))
    see.text((5, 1.3), "white crystals in", pos="center", color="muted")
    see.text((5, 0.4), "closed glass", pos="center", color="muted")
    o = (5.0, 4.9)
    for p in ((0, 0, -1), (-1, 0, 0), (0, -1, 0), (0, 1, 0), (1, 0, 0), (0, 0, 1)):
        x, y, z = seen(p, 28, 18)
        n = math.hypot(x, y)
        a, b = (o[0] + 2.0 * x, o[1] + 2.0 * y), (o[0] + 3.35 * x, o[1] + 3.35 * y)
        do.segment((o[0] + 0.6 * x / n, o[1] + 0.6 * y / n), a, color="ink" if z > -0.2 else "muted", width=1.5)
        do.segment(a, b, color="ink" if z > -0.2 else "muted", width=3.0)
        do.circle(b, 0.42 + 0.06 * z, fill=tint("#C2410C", 0.6), color="#C2410C", width=1.0)
        do.circle(a, 0.42 + 0.06 * z, fill=tint("#334155", 0.45), color="#334155", width=1.0)
        do.label(b, r"\mathrm{O}", pos="center", gap=0, size="footnotesize", tick=True)
        do.label(a, r"\mathrm{C}", pos="center", gap=0, size="footnotesize", tick=True)
    do.circle(o, 0.68, fill=DISC, width=1.1)
    do.label(o, r"\mathrm{Cr}", pos="center", gap=0, size="footnotesize", tick=True)
    do.text((5, 0.4), "one molecule, no charge", pos="center", color="muted")
    symbols.label((5, 7.0), r"\mathrm{Cr(CO)_6}", pos="center")
    symbols.text((5, 5.2), "Cr to C: 191 to 192 pm", pos="center")
    symbols.text((5, 4.1), "C to O: 114 pm", pos="center")
    symbols.text((5, 2.4), r"gap 34,150 cm$^{-1}$", pos="center", color=AIMS)
