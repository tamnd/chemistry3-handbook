"""I2, Chapter 1, fig:wer-two-to-nine. One example for each coordination number. The discs only count."""

import math

from _i2_01 import page, tex, tint

from chb.figlib import FULL, figure

COLOURS = "real"
HUE = {"Cl": "#15803D", "N": "#2563EB", "F": "#4D7C0F", "H": "#64748B"}
CASES = ((2, "Cu", "Cl", "[CuCl2]", "-"), (3, "", "", "", ""), (4, "Pt", "Cl", "[PtCl4]", "2-"), (5, "Cu", "Cl", "[CuCl5]", "3-"),
         (6, "Co", "N", "[Co(NH3)6]", "3+"), (7, "Ta", "F", "[TaF7]", "2-"), (8, "Ta", "F", "[TaF8]", "3-"), (9, "Re", "H", "[ReH9]", "2-"))


@figure("i2-01-coordination-numbers-two-to-nine", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Eight boxes for the coordination numbers 2 to 9. Each has a metal with that many small discs on a ring, only to count: copper with "
            "two chlorine, platinum with four, copper with five, cobalt with six nitrogen, tantalum with seven and with eight fluorine, "
            "rhenium with nine hydrogen. The box of the number 3 is empty.")
def coordination_numbers(c):
    page(c, FULL, 2.9)
    for k, (n, m, kind, formula, charge) in enumerate(CASES):
        x, y = 1.72 + 3.34 * (k % 4), 5.75 - 3.65 * (k // 4)
        c.rounded_rect(x - 1.6, y - 1.95, x + 1.6, y + 1.55, 0.12, color="light", width=1.0)
        c.text((x - 1.3, y + 1.1), rf"\textbf{{{n}}}", gap=0)
        if not m:
            c.circle((x, y + 0.05), 0.33, fill=None, color="#94A3B8", dash="dashed", width=1.0)
            c.text((x, y - 1.5), "no free record", gap=0, color="muted")
            continue
        o = (x, y + 0.1)
        hue = HUE[kind]
        for i in range(n):
            a = math.pi / 2 + 2 * math.pi * i / n
            p = (o[0] + 1.02 * math.cos(a), o[1] + 1.02 * math.sin(a))
            c.segment(o, p, width=1.0, color="#94A3B8")
            c.circle(p, 0.25, fill=tint(hue, 0.76), color=hue, width=1.0)
            c.label(p, rf"\mathrm{{{kind}}}", pos="center", size="footnotesize", tick=True, gap=0)
        c.circle(o, 0.33, fill="#CBD5E1", width=1.1)
        c.label(o, rf"\mathrm{{{m}}}", pos="center", size="footnotesize", tick=True, gap=0)
        c.label((x, y - 1.5), tex(formula, charge), pos="center", gap=0)
