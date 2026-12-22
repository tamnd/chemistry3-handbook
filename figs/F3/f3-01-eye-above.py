"""F3, Chapter 1, fig:val-eye-above. A cylinder in section, read with the eye at the height of the surface and above it."""

from _f3_01 import MEAN, READ, math, tint

from chb.figlib import WIDE, figure

R, ANGLE = 1.25, math.radians(20)                      # cm, and the angle of the look
SHIFT = R * math.tan(ANGLE)
AREA = math.pi * R * R
assert (f"{SHIFT:.2f}", f"{AREA:.1f}", f"{SHIFT * AREA:.1f}") == ("0.45", "4.9", "2.2")
S = 3.0                                                # units of the drawing for one cm


@figure("f3-01-eye-above", size=(WIDE, 3.0), kind="apparatus",
        alt="A glass cylinder cut through the middle. The water surface is lowest in the middle. The marks are on the left wall. A level "
            "line goes from an eye at the left to the lowest point of the surface. A second line comes from an eye higher up, goes "
            "down by 20 degrees to the same point, and crosses the left wall 0.45 centimetres higher.")
def eye_above(c):
    w = R * S
    top, low = 4.6, -3.2

    def sag(x):
        return 0.9 * (abs(x) / w) ** 4                 # the shape of the surface is only drawn

    xs = [-w + 2 * w * k / 60 for k in range(61)]
    c.polygon([(-w, low), *[(x, sag(x)) for x in xs], (w, low)], color=None, fill=tint(READ, 0.75))
    c.path([(x, sag(x)) for x in xs], color=READ, width=1.3)
    for x in (-w, w):
        c.segment((x, low), (x, top), width=1.4)
    for k in range(-4, 7):                             # one mark for each millilitre
        y = k * S / AREA
        c.segment((-w, y), (-w + (0.9 if k % 5 == 0 else 0.5), y), width=0.7)
    far = -9.6
    c.segment((far, 0), (0, 0), color=READ, width=1.1)
    y_eye = -far * math.tan(ANGLE)
    c.segment((far, y_eye), (0, 0), color=MEAN, width=1.1, dash="dashed")
    for y, colour in ((0, READ), (y_eye, MEAN)):       # an eye: a circle with a pupil
        c.circle((far - 0.5, y), 0.5, color=colour, width=1.0, fill="white")
        c.circle((far - 0.22, y - (0.08 if y else 0)), 0.16, color=colour, width=0.6, fill=colour)
    c.point((0, 0), color="ink", r=2.2)
    h = SHIFT * S
    c.point((-w, h), color=MEAN, r=2.4)
    c.point((-w, 0), color=READ, r=2.4)
    c.segment((-w - 0.35, 0.08), (-w - 0.35, h - 0.05), color=MEAN, width=2.0)
    c.text((-w - 1.65, 0.68), "0.45 cm", pos="center", color=MEAN)
    c.text((far - 0.9, -1.0), "eye at the surface", pos="right", gap=0, color=READ)
    c.text((far + 0.3, y_eye + 0.55), "eye too high", pos="right", gap=0, color=MEAN)
    c.text((w + 0.4, 0.4), "lowest point", pos="right", gap=0)
    c.segment((w + 0.3, 0.35), (0.15, 0.05), color="muted", width=0.6)
