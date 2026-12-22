"""Shared by the figures of F2, Chapter 6: a plate, a bath, a flask that hangs in a clamp, a condenser, and a liquid whose colour is its temperature.

The sizes are centimetres of the real thing. `round_flask` of `ch.glass` has its lowest point at `at`.
"""

from _f2_04 import STEEL, tint
from _f2_05 import ring

COLD = "#3B78A8"          # cold
WARM = "#E0A030"          # warm
HOT = "#B3471B"           # hot
BURNT = "#5A3416"         # what sticks to the ground of a pot


def mix(a, b, t):
    """The colour between a and b."""
    pa, pb = ([int(q[i:i + 2], 16) for i in (1, 3, 5)] for q in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(pa, pb, strict=True))


def heat(t, k=0.55):
    """The colour of a share t of the way from cold to hot, mixed with white."""
    t = min(1.0, max(0.0, t))
    colour = mix(COLD, WARM, 2 * t) if t < 0.5 else mix(WARM, HOT, 2 * t - 1)
    return mix(colour, "#FFFFFF", k)


def layered(c, outline, at, high, colour, n=48):
    """Fill a vessel up to the height `high` with bands; colour(z / high) gives the colour of a band."""
    for i in range(n):
        lo, hi = high * i / n, high * (i + 1) / n
        c.path(ring(outline, at, lo if i else None, min(high, hi + 0.02)), closed=True, color=None, fill=colour((i + 0.5) / n))
    top = ring(outline, at, None, high)
    r = max(abs(a - at[0]) for a, b in top if abs(b - at[1] - high) < 1e-6)
    c.segment((at[0] - r, at[1] + high), (at[0] + r, at[1] + high), color=STEEL, width=0.7)


def plate(c, x, top, w=11.0, h=2.6, glow=False, dial=True):
    """A hot plate from the side; `top` is the height of its surface."""
    c.rounded_rect(x - w / 2, top - h, x + w / 2, top - 0.35, 0.3, fill=tint(STEEL, 0.78), width=0.9)
    c.rounded_rect(x - 0.48 * w, top - 0.35, x + 0.48 * w, top, 0.1, fill=HOT if glow else tint(STEEL, 0.4), width=0.8)
    if dial:
        for s in (-1, 1):
            c.circle((x + s * 0.3 * w, top - 0.35 - (h - 0.35) / 2), 0.55, fill="white", width=0.8)
            c.segment((x + s * 0.3 * w, top - 0.35 - (h - 0.35) / 2), (x + s * 0.3 * w + 0.3, top - 0.05 - (h - 0.35) / 2), width=0.9)
