"""P1, Chapter 4, fig:nuc-mass-spectrometer. How a stream of ions is sorted by mass. The two radii go as the square root of
the mass; here the difference is drawn five times too large."""

import math

from _p1_04 import METAL, NEG, POS, arc_pts

from chb.figlib import BACK, WIDE, figure, tint

NEAR = math.sqrt(2 * 34.96885 * 1.66053907e-27 * 3000 / 1.602176634e-19) / 0.5      # m, for 3000 V and 0.5 T
FAR = NEAR * math.sqrt(36.96590 / 34.96885)
assert f"{100 * NEAR:.1f} {100 * FAR:.1f} {2000 * (FAR - NEAR):.0f}" == "9.3 9.6 5"
R35 = 1.75
R37 = R35 * (1 + 5 * (FAR / NEAR - 1))


@figure("p1-04-mass-spectrometer", size=(WIDE, 2.95), kind="apparatus",
        alt="A mass spectrometer from the side. On the left chlorine gas meets a beam of electrons and becomes positive "
            "ions. Two plates with 3000 volts between them push the ions to the right. In the shaded field of a magnet "
            "the stream bends down in a half circle and splits. The ions of mass 35 make the smaller circle, those of mass "
            "37 the larger one. Both arrive at a counter on the left side of the field.")
def mass_spectrometer(c):
    top = 0.0
    c.rounded_rect(0, top - 2 * R37 - 0.45, R37 + 0.5, top + 0.45, 0.05, color="muted", width=0.6, fill=tint(NEG, 0.88),
                   layer=BACK)
    # the source
    c.path([(-2.75, top + 0.42), (-3.75, top + 0.42), (-3.75, top - 0.42), (-2.75, top - 0.42)], color="ink", width=0.9)
    c.arrow((-3.25, top + 1.05), (-3.25, top - 0.3), color=NEG, width=1.0)
    c.text((-3.25, top + 1.05), "electrons", pos="above", gap=2, color=NEG)
    c.arrow((-4.75, top), (-3.8, top), color="muted", width=1.0)
    c.text((-4.8, top), "chlorine", pos="left", gap=1)
    c.text((-3.25, top - 0.44), "ions are made", pos="below", gap=3)
    # the plates
    for x, sign, col in ((-2.4, "+", POS), (-1.5, "\u2212", NEG)):
        for s in (1, -1):
            c.segment((x, top + 0.09 * s), (x, top + 0.62 * s), color="ink", width=2.0)
        c.text((x, top + 0.66), sign, pos="above", gap=1, color=col)
    c.text((-1.95, top + 0.98), "3000 V", pos="above", gap=2)
    # the paths
    c.arrow((-3.1, top), (-0.55, top), color=POS, width=1.5)
    c.segment((-0.6, top), (0.0, top), color=POS, width=1.5)
    for r, w, name in ((R35, 1.8, "35"), (R37, 0.9, "37")):
        c.path(arc_pts(0, top - r, r, 90, -90), color=POS, width=w)
        c.arrow((0, top - 2 * r), (-0.42, top - 2 * r), color=POS, width=w)
        c.text((-0.62, top - 2 * r), name, pos="left", gap=2)
    c.segment((-0.52, top - 2 * R35 + 0.4), (-0.52, top - 2 * R37 - 0.4), color="ink", width=2.6)
    c.text((-1.1, top - R35 - R37), "counter", pos="left", gap=2)
    for k, words in enumerate(("field", "of a", "magnet")):
        c.text((0.15, top - R35 + 0.4 - 0.4 * k), words, pos="right", gap=0)
