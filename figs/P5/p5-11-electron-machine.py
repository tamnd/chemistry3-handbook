"""P5, Chapter 11, fig:pes-machine. The parts of the instrument that sorts electrons by their speed."""

import math

from _p5 import GLASS, GREY, JUMP, LOST, STRUT, WRONG, electron, page, photon, says, tint

from chb.figlib import FULL, figure

X, Y, INNER, MID, OUTER = 8.3, 2.75, 1.25, 2.1, 2.95


def arc(r, a=0, b=180, n=60):
    return [(X + r * math.cos(math.radians(a + (b - a) * k / n)), Y + r * math.sin(math.radians(a + (b - a) * k / n))) for k in range(n + 1)]


def way(end, stop, n=50):
    """The way of an electron that starts on the middle circle at 180 degrees and reaches the radius `end` at the angle `stop`."""
    out = []
    for k in range(n + 1):
        t = k / n
        r, a = MID + (end - MID) * t**1.8, math.radians(180 + (stop - 180) * t)
        out.append((X + r * math.cos(a), Y + r * math.sin(a)))
    return out


@figure("p5-11-electron-machine", size=(FULL, 2.6), kind="apparatus",
        alt="A closed box with a lamp on the left, a small space with gas, a slit, and two curved plates in the form of half circles. Three ways of electrons "
            "start at the slit: the slow one bends inward to the inner plate, the fast one hits the outer plate, and the middle one goes round to a counter.")
def machine(c):
    page(c, FULL, 2.6)
    c.rounded_rect(0.1, 0.1, 13.3, 6.45, 0.25, color=GLASS, width=1.6, fill=tint(GLASS, 0.95))
    c.rounded_rect(0.5, 0.65, 2.3, 1.75, 0.12, color=GREY, width=1.0, fill="#FBF3CF")
    c.text((1.4, 1.2), STRUT + "lamp")
    photon(c, (2.45, 1.2), (5.25, 1.2), JUMP, waves=11)
    c.text((3.75, 1.45), STRUT + "21.22 eV", pos="above", color=JUMP)
    c.rounded_rect(5.35, 0.65, 7.05, 1.75, 0.12, color=GREY, width=1.0, fill="white")
    for x, y in ((5.62, 0.95), (5.75, 1.45), (6.45, 0.9), (6.75, 1.4), (6.02, 1.5), (6.75, 0.95), (6.1, 0.98)):
        c.circle((x, y), 0.05, color=GREY, width=0.4, fill=GREY)
    c.text((5.25, 0.42), STRUT + "gas", pos="right", color="mutedtext", gap=8)
    sx = X - MID
    c.segment((sx - 0.55, 2.2), (sx - 0.08, 2.2), width=2.4)
    c.segment((sx + 0.08, 2.2), (sx + 0.55, 2.2), width=2.4)
    c.text((sx - 0.65, 2.2), STRUT + "slit", pos="left")
    for r, w in ((INNER, 3.4), (OUTER, 3.4)):
        c.path(arc(r), color=GREY, width=w)
    c.text((X, Y + 0.62), STRUT + "inner plate, $+$")
    c.text((X + 1.95, Y + 2.75), STRUT + "outer plate, $-$", pos="right")
    c.path([(sx, 1.3), (sx, Y)], color=LOST, width=1.6)
    c.path(way(INNER + 0.05, 88), color=WRONG, width=1.3, dash="dashed")
    c.path(way(OUTER - 0.05, 98), color=WRONG, width=1.3, dash="dotted")
    c.path(arc(MID), color=LOST, width=1.8)
    c.arrow((X + MID, Y), (X + MID, 1.9), color=LOST, width=1.8)
    electron(c, X + MID * math.cos(math.radians(40)), Y + MID * math.sin(math.radians(40)))
    c.text((X - 2.0, Y + 2.85), STRUT + "too fast", pos="left", color=WRONG)
    c.segment((X - 2.0, Y + 2.8), (X - 1.05, Y + 2.5), color=WRONG, width=0.6)
    c.text((X - 3.4, Y + 1.35), STRUT + "too slow", pos="left", color=WRONG)
    c.segment((X - 3.4, Y + 1.35), (X - 0.95, Y + 1.32), color=WRONG, width=0.6)
    c.rounded_rect(X + MID - 0.85, 0.85, X + MID + 0.85, 1.85, 0.1, color=GREY, width=1.0, fill=tint(GREY, 0.85))
    c.text((X + MID, 1.35), STRUT + "counter")
    c.arrow((12.4, 0.95), (12.4, 0.25), color=GLASS, width=2.0)
    c.text((12.4, 1.2), STRUT + "pumps")
    says(c, 3.4, 5.95, "drawn, not to scale")
