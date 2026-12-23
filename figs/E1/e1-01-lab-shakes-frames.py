"""E1, Chapter 1, fig:soa-shakes-frames. The home lab with the bar of soap in four frames."""

from _e1 import page
from _e1_01 import CREAM, SCUM, STRUT, WATER, foam, jar, tint

from chb.figlib import FILL, FULL, figure

COLOURS = "real"
SOAPY = "#EDEBDD"


def cup(c, x, y, w, h, level, fill):
    """An open plastic cup, wider at the top, with the middle of its floor at (x, y)."""
    side = lambda v: 0.5 * w * (0.8 + 0.2 * v / h)
    c.path([(x - side(0), y), (x + side(0), y), (x + side(level), y + level), (x - side(level), y + level)], closed=True, color=None, fill=fill, layer=FILL)
    c.segment((x - side(level), y + level), (x + side(level), y + level), color=WATER, width=0.8)
    c.path([(x - side(h), y + h), (x - side(0), y), (x + side(0), y), (x + side(h), y + h)], color="ink", width=1.0)


def syringe(c, x, y, s=1.0, fill=SOAPY):
    """A syringe that points down, with its tip at (x, y)."""
    c.path([(x - 0.05 * s, y), (x + 0.05 * s, y), (x + 0.05 * s, y + 0.3 * s), (x - 0.05 * s, y + 0.3 * s)], closed=True, color="ink", width=0.7, fill="white")
    c.path([(x - 0.17 * s, y + 0.3 * s), (x + 0.17 * s, y + 0.3 * s), (x + 0.17 * s, y + 1.5 * s), (x - 0.17 * s, y + 1.5 * s)], closed=True, color="ink", width=0.8, fill="white")
    c.path([(x - 0.13 * s, y + 0.34 * s), (x + 0.13 * s, y + 0.34 * s), (x + 0.13 * s, y + 0.8 * s), (x - 0.13 * s, y + 0.8 * s)], closed=True, color=None, fill=fill)
    c.segment((x, y + 0.85 * s), (x, y + 1.85 * s), color="ink", width=1.6)
    c.segment((x - 0.2 * s, y + 1.85 * s), (x + 0.2 * s, y + 1.85 * s), color="ink", width=1.6)


@figure("e1-01-lab-shakes-frames", size=(FULL, 2.6), kind="drawing",
        alt="Four frames. One: flakes fall from a bar of soap into an open cup of warm water. Two: three jars marked S, T and W, each a quarter full of water. "
            "Three: a syringe puts half a millilitre of soap into an open jar, and the closed jar is shaken ten times. Four: two closed jars after 30 "
            "seconds, one with grey flakes and no foam, which gets the next portion, and one with a foam, where the count is written down.")
def shakes_frames(c):
    page(c, FULL, 2.6)
    w, base = 3.2, 1.75
    for k, (one, two) in enumerate((("2 g in 200 mL of", "soft water; let cool"), ("50 mL of water", "in each jar"), ("0.5 mL of soap,", "ten shakes"), ("30 seconds:", "does foam stay?"))):
        x = 0.1 + 3.36 * k
        c.rounded_rect(x, 1.35, x + w, 6.45, 0.12, color="muted", width=0.7)
        c.text((x + 0.32, 6.1), STRUT + str(k + 1), color="mutedtext")
        c.text((x + w / 2, 0.9), STRUT + one)
        c.text((x + w / 2, 0.45), STRUT + two)
    # 1
    x = 1.7
    cup(c, x, base, 2.0, 2.0, 1.45, SOAPY)
    c.rounded_rect(x - 0.75, 5.0, x + 0.75, 5.6, 0.18, color="ink", width=0.9, fill=CREAM)
    for a, b in ((-0.4, 4.6), (0.1, 4.75), (0.42, 4.35), (-0.15, 4.2), (0.2, 3.95), (-0.35, 3.0), (0.3, 2.8), (-0.05, 2.45), (0.45, 2.2)):
        c.path([(x + a - 0.14, b), (x + a, b + 0.07), (x + a + 0.14, b + 0.01), (x + a, b - 0.05)], closed=True, color="#8C7A45", width=0.4, fill=CREAM)
    # 2
    for j, name in enumerate("STW"):
        x = 3.62 + 1.0 * j
        jar(c, x, base, 0.86, 2.6, 0.7, lid=False)
        c.text((x + 0.43, base + 1.6), STRUT + name, pos="center")
    # 3
    jar(c, 7.0, base, 0.98, 2.6, 0.72, lid=False)
    syringe(c, 7.49, base + 2.35)
    jar(c, 8.6, base, 0.98, 2.6, 0.72)
    for s in (-1, 1):
        for r in (0.68, 0.84):
            c.path([(9.09 + s * r, base + 1.95), (9.09 + s * (r + 0.07), base + 1.45), (9.09 + s * r, base + 0.95)], smooth=True, color="ink", width=0.8)
    # 4
    x = 10.42
    jar(c, x, base, 1.1, 2.6, 0.74, fill="#D5DCDD")
    for j in range(9):
        u, v = (j * 0.754878 + 0.13) % 1, (j * 0.569840 + 0.2) % 1
        c.circle((x + 0.13 + 0.84 * u, base + 0.1 + 0.55 * v), 0.045, color="#6B675E", width=0.3, fill=SCUM)
    c.text((x + 0.55, 5.45), STRUT + "no:")
    c.text((x + 0.55, 5.03), STRUT + "again")
    x = 11.88
    y = jar(c, x, base, 1.1, 2.6, 0.74, fill=tint(WATER, 0.78))
    foam(c, x + 0.04, x + 1.06, y - 0.03, y + 0.6, 0.12, 2)
    c.text((x + 0.55, 5.45), STRUT + "yes:")
    c.text((x + 0.55, 5.03), STRUT + "write")
