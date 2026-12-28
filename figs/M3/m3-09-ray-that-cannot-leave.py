"""M3, Chapter 9, fig:lum-ray. The still picture of the moving figure: a ray in glass meets the face to the air at 25, 41.0 and 60 degrees."""

import math

from _m3_09 import BACK, FILL, GLASS, bend, page, ray, rect, to, words

from chb.figlib import FULL, figure

H = 2.35
COLOURS = "real"
N = 1.523
LIMIT = math.degrees(math.asin(1 / N))
assert round(LIMIT, 1) == 41.0


@figure("m3-09-ray-that-cannot-leave", size=(FULL, H), kind="drawing",
        alt="Three pictures of a ray that comes from below in glass and meets the flat face to the air. At 25 degrees it leaves and bends away from the upright line, to 40 degrees, and a thin ray turns back. At "
            "41.0 degrees the ray outside lies along the face. At 60 degrees nothing leaves, and the whole ray turns back into the glass.")
def leave(c):
    page(c, FULL, H)
    assert round(bend(25, N, 1)) == 40
    for i, a in enumerate((25, LIMIT, 60)):
        x0 = 0.2 + 4.45 * i
        x1, m, y = x0 + 4.15, x0 + 2.075, 3.15
        rect(c, x0, 0.75, x1, y, colour=None, width=0, fill=GLASS, layer=BACK)
        c.segment((x0, y), (x1, y), color="#5B8FA3", width=1.4, layer=FILL)
        c.segment((m, 1.0), (m, 5.2), color="muted", width=0.7, dash="dashed")
        far = 2.25 / math.cos(math.radians(a)) if a < 45 else 1.85 / math.sin(math.radians(a))
        ray(c, [to((m, y), 270 - a, min(far, 2.4)), (m, y)], width=3.0, tip=False)
        out = bend(a, N, 1) if a < LIMIT - 1e-6 else (90 if a < 45 else None)
        if out == 90:
            ray(c, [(m, y + 0.04), (m + 1.95, y + 0.04)], width=2.0)
            ray(c, [(m, y), to((m, y), 270 + a, 2.4)], width=2.4)
        elif out:
            ray(c, [(m, y), to((m, y), 90 - out, 2.1)], width=2.8)
            ray(c, [(m, y), to((m, y), 270 + a, 2.35)], width=0.9)
        else:
            ray(c, [(m, y), to((m, y), 270 + a, 2.1)], width=3.0)
        c.arc((m, y), 0.85, 270 - a, 270, color="ink", width=0.8)
        words(c, x0 + 0.15, 5.55, f"{a:.1f}°" if out == 90 else f"{a}°", pos="right", gap=0)
        words(c, m, 0.35, ("most of it leaves", "it lies on the face", "all of it stays")[i])
        if i == 0:
            words(c, x0 + 0.15, 3.55, "air", pos="right", gap=0, colour="mutedtext")
            words(c, x0 + 0.15, 2.75, "glass", pos="right", gap=0, colour="mutedtext")
