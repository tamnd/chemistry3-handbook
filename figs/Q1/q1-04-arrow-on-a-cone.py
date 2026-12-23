"""Q1, Chapter 4, fig:vib-arrow-on-a-cone. The length and the part along the axis of the angular momentum for J = 2, and the cones for M = 2 and M = -1."""

from _q1_04 import BACK, FILL, FULL, GREY, INK, KINETIC, PLUS, math, np, page, text, tint

from chb.figlib import figure

H = 3.3
LENGTH = math.sqrt(6)
assert round(LENGTH, 2) == 2.45 and round(math.degrees(math.acos(2 / LENGTH))) == 35


@figure("q1-04-arrow-on-a-cone", size=(FULL, H), kind="drawing",
        alt="Left, a half circle with the radius 2.45 around the foot of an upright axis. Five arrows of this length end at the heights 2, 1, 0, minus 1 and minus 2, and none lies on the axis. Right, a cone around the axis for "
            "M = 2 with the arrow at five places of its rim.")
def cones(c):
    page(c, FULL, H)
    k = 1.38
    x0, y0 = 2.2, 4.15
    c.path([(x0 + k * LENGTH * math.cos(t), y0 + k * LENGTH * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 120)], color=GREY, width=0.6, dash="dashed", layer=BACK)
    c.path([(x0, y0 - 3.75), (x0, y0 + 3.85)], color=INK, width=0.8, arrow="->")
    text(c, x0, y0 + 3.75, "axis", INK, "right", gap=4)
    for m in range(-2, 3):
        y, x = y0 + k * m, x0 + k * math.sqrt(6 - m * m)
        c.segment((x0, y), (x, y), color=tint(KINETIC, 0.4), width=0.6, dash="dashed")
        c.tick((x0, y), (-1, 0))
        text(c, x0, y, f"$M = {m}$", KINETIC, "left", gap=6)
        c.arrow((x0, y0), (x, y), color=PLUS, width=1.5)
    text(c, x0 + k * math.sqrt(2) + 0.35, y0 + 2 * k + 0.2, r"length $2.45\,\hbar$", PLUS, "right", gap=0)
    # the cone of M = 2
    x1, y1, k = 9.9, 1.1, 2.0
    rad, top, flat = k * math.sqrt(2), y1 + 2 * k, 0.27
    rim = lambda t: (x1 + rad * math.cos(t), top + flat * rad * math.sin(t))
    c.path([(x1, y1), *[rim(t) for t in np.linspace(math.pi, 2 * math.pi, 80)]], closed=True, color=None, fill=tint(PLUS, 0.88), layer=FILL)
    c.path([rim(t) for t in np.linspace(0, 2 * math.pi, 120)], closed=True, color=PLUS, fill=tint(PLUS, 0.8), width=0.9, layer=FILL)
    for t in (0.0, math.pi):
        c.segment((x1, y1), rim(t), color=tint(PLUS, 0.4), width=0.8)
    for t in (math.pi * 1.15, math.pi * 1.38, math.pi * 1.62):
        c.arrow((x1, y1), rim(t), color=tint(PLUS, 0.45), width=1.2)
    c.arrow((x1, y1), rim(math.pi * 1.86), color=PLUS, width=1.9)
    c.path([(x1, y1), (x1, y1 + 6.4)], color=INK, width=0.8, arrow="->")
    c.segment((x1 - 0.12, top), (x1 + 0.12, top), color=INK, width=1.0)
    text(c, x1, top, r"$2\hbar$", KINETIC, "above right", gap=4)
    text(c, x1, y1 + 6.2, "axis", INK, "right", gap=4)
    text(c, x1, 0.55, "cone of $M = 2$", INK)
