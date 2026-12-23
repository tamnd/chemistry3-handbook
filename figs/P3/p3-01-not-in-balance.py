"""P3, Chapter 1, fig:zer-not-in-balance. A copper rod between boiling water and ice water, when the readings no longer change."""

from _p3 import HEAT, STRUT, page, tint
from _p3_01 import COLD, ICE, WARM

from chb.figlib import FULL, figure

W, H = FULL, 2.5


def mix(t):
    """The colour of a slice: from cold at t = 0 to warm at t = 1."""
    a, b = (29, 78, 216), (190, 18, 60)
    return "#" + "".join(f"{round(255 - 0.6 * (255 - (p + (q - p) * t))):02X}" for p, q in zip(a, b, strict=True))


@figure("p3-01-not-in-balance", size=(W, H), kind="drawing",
        alt="A copper rod with its left end in boiling water and its right end in ice water. Its colour goes from red to blue. Readings along it say 100, 80, 60, 40, 20 and 0 degrees Celsius. "
            "An arrow says that heat flows all the time. One thin slice is lifted out: 60 degrees.")
def rod(c):
    page(c, W, H)
    y, h = 3.0, 0.62
    for x0, x1, colour, words in ((0.25, 2.55, WARM, "boiling water"), (10.9, 13.2, COLD, "ice water")):
        c.polygon([(x0, 1.15), (x1, 1.15), (x1, 3.95), (x0, 3.95)], fill=tint(colour, 0.85), color=None)
        c.text(((x0 + x1) / 2, 0.65), STRUT + words)
    a, b = 1.75, 11.7
    n = 60
    for k in range(n):
        p, q = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
        inside = min(1, max(0, ((p + q) / 2 - 2.55) / (10.9 - 2.55)))
        c.polygon([(p, y), (q + 0.01, y), (q + 0.01, y + h), (p, y + h)], fill=mix(1 - inside), color=None)
    c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], color="ink", width=1.0)
    for x0, x1 in ((0.25, 2.55), (10.9, 13.2)):
        left = x0 < 5
        c.path([(x0, 4.4), (x0, 1.15), (x1, 1.15), (x1, y)] if left else [(x0, y), (x0, 1.15), (x1, 1.15), (x1, 4.4)], color="ink", width=1.3)
        c.segment((x1, y + h), (x1, 4.4), color="ink", width=1.3) if left else c.segment((x0, y + h), (x0, 4.4), color="ink", width=1.3)
    for x, z in ((12.1, 3.4), (12.6, 3.5), (12.35, 2.35)):
        c.polygon([(x, z), (x + 0.4, z + 0.04), (x + 0.37, z + 0.4), (x - 0.03, z + 0.36)], fill="white", color=ICE, width=0.8)
    for x, z in ((0.7, 1.6), (1.2, 2.3), (0.6, 2.9), (2.1, 1.9), (1.7, 1.45)):
        c.circle((x, z), 0.09, color=WARM, width=0.6, fill="white", n=20)
    for t in (100, 80, 60, 40, 20, 0):
        x = 2.55 + (10.9 - 2.55) * (100 - t) / 100
        c.segment((x, y + h), (x, y + h + 0.28), color="ink", width=0.8)
        c.text((x, y + h + 0.95) if t in (0, 100) else (x, y + h + 0.33), STRUT + f"{t} °C", pos="above", gap=0)
    x = 2.55 + (10.9 - 2.55) * 0.4
    c.polygon([(x - 0.09, y - 1.35), (x + 0.09, y - 1.35), (x + 0.09, y - 1.35 + h), (x - 0.09, y - 1.35 + h)], fill=mix(0.6), color="ink", width=0.9)
    c.arrow((x, y - 0.08), (x, y - 0.62), color="muted", width=0.8)
    c.text((x + 0.25, y - 1.04), STRUT + "one thin slice: 60 °C", pos="right", gap=0)
    c.arrow((4.6, 5.25), (8.9, 5.25), color=HEAT, width=2.0)
    c.text((6.75, 5.32), STRUT + "heat flows all the time", pos="above", gap=0, color=HEAT)
