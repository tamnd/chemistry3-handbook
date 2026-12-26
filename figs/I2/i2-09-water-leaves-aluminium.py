"""I2, Chapter 9, fig:hsb-water-leaves. Aluminium(III) and fluoride with their water, before and after they meet. A model, not to scale."""

import math

from _i2_09 import DISC, HALIDE, METAL, STRUT, ball, page, tint, water

from chb.figlib import FULL, figure


def ring(c, p, r, angles, k=1.0, out=True, free=False):
    """Water at a distance r. out: the oxygen looks inwards and the hydrogen atoms look outwards."""
    for a in angles:
        t = math.radians(a)
        water(c, (p[0] + r * math.cos(t), p[1] + r * math.sin(t)), a if out else a + 180, k, free)


@figure("i2-09-water-leaves-aluminium", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two pictures. Before: an aluminium ion with six water molecules whose oxygen looks at it, and a fluoride ion with five water molecules whose hydrogen looks at it. "
            "After: aluminium with five water molecules and the fluoride beside it, the fluoride with three, and three molecules of water that are free.")
def leaves(c):
    page(c, FULL, 2.3)
    before = 0
    al, f = (1.85, 2.9), (5.0, 2.9)
    six = [30 + 60 * k for k in range(6)]
    ring(c, al, 1.12, six)
    five = [36 + 72 * k for k in range(5)]
    ring(c, f, 1.0, five, out=False)
    before = len(six) + len(five)
    c.circle(al, 0.42, fill=DISC, color=METAL, width=1.2)
    c.label(al, r"\mathrm{Al^{3+}}", pos="center", gap=0)
    ball(c, f, 0.5, HALIDE["F"])
    c.label(f, r"\mathrm{F^-}", pos="center", gap=0)
    c.arrow((6.6, 2.9), (7.5, 2.9), width=1.5)
    al, f = (9.15, 2.9), (10.17, 2.9)
    kept = [60, 120, 180, 240, 300]
    ring(c, al, 1.12, kept)
    near = [50, 0, -50]
    ring(c, f, 1.0, near, out=False)
    ball(c, f, 0.5, HALIDE["F"])
    c.circle(al, 0.42, fill=DISC, color=METAL, width=1.2)
    c.label(al, r"\mathrm{Al}", pos="center", gap=0)
    c.label(f, r"\mathrm{F}", pos="center", gap=0)
    free = ((12.2, 4.4, 200), (12.7, 3.0, 80), (12.15, 1.5, 320))
    for x, y, a in free:
        water(c, (x, y), a, 1.0, True)
    assert before == len(kept) + len(near) + len(free) == 11
    c.text((3.4, 5.35), STRUT + r"\textbf{before}: 11 molecules are held", gap=0)
    c.text((10.2, 5.35), STRUT + r"\textbf{after}: 8 are held, 3 are free", gap=0)
    c.text((6.7, 0.4), STRUT + "a model: the count in the outer rows is not known", gap=0, color="mutedtext")
