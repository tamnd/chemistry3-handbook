"""P1, Chapter 6, fig:orb-nickel-beam. Electrons of 54 V fall straight on a nickel crystal, and a strong beam leaves at 50
degrees: the numbers of davisson1927 (page 717, and 2.15 angstrom for the rows, page 724)."""

import math

from _p1_06 import NEG, SHADE, wavelength

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

D, OUT = 215.0, math.radians(50)
assert round(math.degrees(math.asin(wavelength(54) / D)), 1) == 50.9 and round(D * math.sin(OUT), 1) == 164.7


def turn(p, a, r):
    """From p, the distance r in the direction that is the angle a from straight up, to the right."""
    return (p[0] + r * math.sin(a), p[1] + r * math.cos(a))


@figure("p1-06-nickel-beam", size=(FULL, 2.7), kind="apparatus",
        alt="On the left the experiment from the side: an electron gun shoots down on a crystal of nickel, and a small "
            "collector on an arm can stand at each angle; it stands at 50 degrees, where the strong beam leaves. On the "
            "right the surface much larger: rows of atoms at the distance of 215 picometres. Two neighbouring rays leave "
            "at 50 degrees, and a thick piece shows the extra way of one of them, one wavelength.")
def nickel_beam(c):
    o = (2.4, 0.6)
    c.polygon([(1.6, 0.6), (3.2, 0.6), (3.2, 0.2), (1.6, 0.2)], color="ink", width=0.8, fill="#C9CED6")
    c.text((2.4, 0.15), "crystal of nickel", pos="below", gap=2, size="footnotesize")
    c.rounded_rect(2.05, 3.7, 2.75, 4.7, 0.08, color="ink", width=0.8, fill="light")
    c.text((2.0, 4.2), "electron gun", pos="left", gap=3, size="footnotesize")
    c.text((2.0, 3.75), "54 V", pos="left", gap=3, size="footnotesize")
    c.arrow((2.4, 3.65), (2.4, 0.68), color=NEG, width=1.4)
    end = turn(o, OUT, 2.75)
    c.arrow(turn(o, OUT, 0.1), end, color=NEG, width=1.4)
    arc = [turn(o, math.radians(t), 3.1) for t in range(20, 91, 2)]
    c.path(arc, color="muted", width=0.6, dash="dashed")
    a, b = turn(o, OUT - 0.09, 2.85), turn(o, OUT + 0.09, 2.85)
    a2, b2 = turn(o, OUT - 0.08, 3.35), turn(o, OUT + 0.08, 3.35)
    c.polygon([a, b, b2, a2], color="ink", width=0.8, fill="light")
    c.text(turn(o, OUT, 3.35), "collector", pos="above", gap=8, size="footnotesize")
    c.path([turn(o, math.radians(t), 1.0) for t in range(0, 51, 2)], color="ink", width=0.7)
    c.text(turn(o, OUT / 2, 1.0), "50°", pos="above", gap=3, size="footnotesize")
    # the rows of atoms
    x0, y0, s = 7.7, 1.15, 2.15
    for j in range(3):
        for i in range(-1 if j else 0, 3 if j == 0 else 3):
            p = (x0 + s * (i + 0.33 * j), y0 - 0.62 * j)
            if 6.9 < p[0] < 13.2:
                c.circle(p, 0.3, color="#64748B", width=0.7, fill=tint("#94A3B8", 0.35 + 0.22 * j), layer=BACK)
    p, q = (x0, y0), (x0 + s, y0)
    for r in (p, q):
        c.arrow((r[0], 4.5), (r[0], y0 + 0.06), color=NEG, width=1.1)
        c.arrow(r, turn(r, OUT, 3.1), color=NEG, width=1.1)
    foot = turn(p, OUT, s * math.sin(OUT))
    c.segment(p, foot, color="ink", width=2.6)
    c.segment(q, foot, color="ink", width=0.7, dash="dashed")
    c.text((x0 + 0.08, 2.62), "extra way", pos="right", gap=2, size="footnotesize")
    y = y0 - 1.75
    c.arrow((x0 + s / 2, y), (x0, y), color="ink", width=0.7)
    c.arrow((x0 + s / 2, y), (x0 + s, y), color="ink", width=0.7)
    for x in (x0, x0 + s):
        c.segment((x, y - 0.12), (x, y0 - 0.3), color=SHADE, width=0.4)
    c.text((x0 + s / 2, y), "215 pm", pos="below", gap=3, size="footnotesize")
