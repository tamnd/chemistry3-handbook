"""M3, Chapter 6, fig:jnc-escape. Rays from one point below a flat face of a crystal with the index 2.4: inside the cone of 24.6 degrees they leave."""

from _m3_06 import (
    ANTI,
    BACK,
    CRYSTAL,
    ELECTRON,
    FULL,
    GLOW,
    MARK,
    figure,
    math,
    page,
    say,
)

INDEX = 2.4
LIMIT = math.degrees(math.asin(1 / INDEX))
assert round(LIMIT, 1) == 24.6 and round((1 - math.cos(math.radians(LIMIT))) / 2, 3) == 0.045


@figure("m3-06-light-that-stays-inside", size=(FULL, 2.9), kind="drawing",
        alt="A block of crystal with a flat upper face and a bright point below it. Rays within a narrow cone of 24.6 degrees around the upright pass the face and bend outward. Rays that come "
            "in flatter are thrown back into the crystal.")
def rays(c):
    page(c, FULL, 2.9)
    face, x0, y0 = 4.6, 6.65, 1.7
    c.polygon([(0.5, 0.6), (12.8, 0.6), (12.8, face), (0.5, face)], color=None, fill=CRYSTAL, layer=BACK)
    c.segment((0.5, face), (12.8, face), color="ink", width=1.4)
    h = face - y0
    edge = h * math.tan(math.radians(LIMIT))
    c.polygon([(x0, y0), (x0 - edge, face), (x0 + edge, face)], color=None, fill=GLOW, layer=BACK)
    for t in (-20, -10, 0, 10, 20):
        a = math.radians(t)
        out = math.asin(INDEX * math.sin(a))
        x = x0 + h * math.tan(a)
        c.path([(x0, y0), (x, face), (x + 2.3 * math.sin(out), face + 2.3 * math.cos(out))], color=ELECTRON, width=1.4, arrow="->")
    for t in (-58, -45, -33, 33, 45, 58):
        a = math.radians(t)
        x = x0 + h * math.tan(a)
        low = 0.9 if abs(t) > 50 else 2.4
        c.path([(x0, y0), (x, face), (x + low * math.tan(a), face - low)], color=ANTI, width=1.2, arrow="->")
    c.circle((x0, y0), 0.12, color="ink", width=1, fill="ink", layer=MARK)
    say(c, 0.8, face + 0.4, "air", pos="right")
    say(c, 0.8, 1.0, "crystal, index 2.4", pos="right")
    say(c, 9.3, face + 1.7, "4.5 percent leave", pos="right")
    say(c, 12.6, 1.0, "thrown back", pos="left")
    say(c, x0, 1.05, r"cone, half angle 24.6°")
