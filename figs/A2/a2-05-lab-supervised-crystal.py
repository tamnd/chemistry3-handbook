"""A2, Chapter 5, fig:ifr-lab-supervised-crystal. A drop on the crystal from the side, and the curve of ethanol on the screen."""

from _a2_05 import BACK, FULL, GREY, INFRARED, WIDTH, Curve, film, frame, math, page, text, tint

from chb.figlib import figure

H = 2.75


@figure("a2-05-lab-supervised-crystal", size=(FULL, H), kind="drawing",
        alt="On the left a small crystal in a metal plate with a drop on it. Light comes from below, turns round at the upper face of the crystal and goes back down. A thin layer at the bottom of the drop is coloured, because the light goes in only so far. On the right a screen shows the curve of ethanol with its wide valley at the left.")
def crystal(c):
    page(c, FULL, H)
    top, x0, x1, m = 3.6, 2.0, 4.4, 3.2
    for a, b in ((0.3, x0), (x1, 6.1)):
        c.polygon([(a, top - 0.55), (b, top - 0.55), (b, top), (a, top)], color="ink", width=0.8, fill=tint(GREY, 0.5))
    c.polygon([(x0, top), (x1, top), (x1 - 0.45, top - 1.3), (x0 + 0.45, top - 1.3)], color="ink", width=1.0, fill=tint(GREY, 0.88))
    r, up = 1.0, 0.85
    arc = [(m + r * math.cos(math.pi * k / 40), top + up * math.sin(math.pi * k / 40) ** 0.8) for k in range(41)]
    c.polygon(arc, color="ink", width=1.0, fill="white")
    skin = 0.17
    c.polygon([(m - r + 0.02, top + 0.02), (m + r - 0.02, top + 0.02), (m + r - 0.03, top + skin), (m - r + 0.03, top + skin)], color=None, fill=tint(INFRARED, 0.35))
    c.arrow((m - 1.55, top - 2.55), (m - 0.06, top - 0.04), color=INFRARED, width=1.8)
    c.arrow((m + 0.06, top - 0.04), (m + 1.55, top - 2.55), color=INFRARED, width=1.8)
    text(c, m, top + 1.45, "drop of ethanol")
    text(c, m - 1.7, 0.72, "light in", color=INFRARED)
    text(c, m + 1.7, 0.72, "light out", color=INFRARED)
    text(c, 0.35, top - 0.95, "metal plate", pos="right", gap=0)
    text(c, 6.1, top - 0.95, "crystal", pos="left", gap=0)
    c.segment((4.95, top - 0.98), (4.25, top - 0.75), width=0.6)
    c.segment((m + 0.7, top + 0.1), (4.75, top + 0.85), width=0.6)
    text(c, 4.8, top + 1.3, "a few", pos="right", gap=0)
    text(c, 4.8, top + 0.88, "micrometres", pos="right", gap=0)
    a, b = 7.3, WIDTH - 0.15
    frame(c, a, b, 1.35, 6.3, width=1.6)
    c.polygon([(9.4, 0.75), (11.1, 0.75), (10.9, 1.35), (9.6, 1.35)], color="ink", width=0.8, fill=tint(GREY, 0.6), layer=BACK)
    c.segment((8.7, 0.75), (11.8, 0.75), width=1.6)
    Curve(c, (a + 0.35, b - 0.4, 2.75, 5.85), film("ethanol", 8), 4000, 600, (4000, 3000, 2000, 1000), "wavenumber in cm$^{-1}$")
