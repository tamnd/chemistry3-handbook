"""P1, Chapter 4, fig:nuc-opening. The picture of Rutherford (a shell comes back from tissue paper), and what was counted:
the flashes on three equal screens in equal times, one dot for one flash, from Table II of geiger1913 (gold)."""

from _p1_04 import FLASHES, GLOW, METAL, dots_in_circle

from chb.figlib import BACK, FULL, figure, tint

BASE = FLASHES[150]
NUMBER = {a: round(FLASHES[a] / BASE) for a in (22.5, 60, 150)}
assert NUMBER == {22.5: 825, 60: 14, 150: 1}


def gun(c, x, y):
    """A gun with a long barrel that points to the right, on two wheels."""
    c.path([(x, y + 0.62), (x + 2.5, y + 0.74), (x + 2.5, y + 1.06), (x, y + 1.22)], closed=True, color="ink", width=0.8,
           fill=tint(METAL, 0.55))
    c.rounded_rect(x - 0.25, y + 0.56, x + 0.35, y + 1.28, 0.1, color="ink", width=0.8, fill=tint(METAL, 0.4))
    c.path([(x + 0.2, y + 0.7), (x - 1.0, y - 0.12), (x - 0.7, y - 0.12), (x + 0.9, y + 0.68)], closed=True, color="ink",
           width=0.8, fill=tint(METAL, 0.7), layer=BACK)
    c.circle((x + 0.75, y + 0.38), 0.5, color="ink", width=0.9, fill="white")
    c.circle((x + 0.75, y + 0.38), 0.1, color="ink", width=0.8, fill=tint(METAL, 0.4))
    for dx, dy in ((0.4, 0), (0, 0.4), (0.283, 0.283), (0.283, -0.283)):
        for s in (1, -1):
            c.segment((x + 0.75 + 0.25 * s * dx, y + 0.38 + 0.25 * s * dy), (x + 0.75 + s * dx, y + 0.38 + s * dy),
                      color="muted", width=0.6)


def shell(c, x, y, s=1):
    """A shell with its point to the right (s = 1) or to the left (s = -1)."""
    c.path([(x - 0.42 * s, y - 0.15), (x + 0.12 * s, y - 0.15), (x + 0.34 * s, y - 0.08), (x + 0.48 * s, y),
            (x + 0.34 * s, y + 0.08), (x + 0.12 * s, y + 0.15), (x - 0.42 * s, y + 0.15)], closed=True, color="ink",
           width=0.8, fill=tint(METAL, 0.3))


@figure("p1-04-opening", size=(FULL, 2.35), kind="story",
        alt="Left: a gun fires a shell at a thin sheet of tissue paper, and an arrow shows the shell coming back to the gun. "
            "Right: three round screens of the same size, with one dot for each flash of light. At 22.5 degrees from the "
            "beam there are 825 dots, at 60 degrees 14, and at 150 degrees, behind the source side of the foil, one dot.")
def opening(c):
    c.segment((0.0, 0), (6.9, 0), color="muted", width=0.7)
    gun(c, 1.1, 0.12)
    c.path([(6.1, 0), (6.16, 0.8), (6.08, 1.6), (6.17, 2.4), (6.12, 3.1)], color="muted", width=1.6)
    c.text((6.12, 3.1), "tissue paper", pos="above", gap=3, color="muted")
    c.arrow((3.75, 1.02), (5.95, 1.1), color="muted", width=0.8, dash="dashed")
    back = [(5.95 - 3.55 * t, 1.25 + 3.36 * t - 2.86 * t * t) for t in (i / 40 for i in range(41))]
    c.curve(back, color="ink", width=1.1)
    c.arrow(back[-2], back[-1], color="ink", width=1.1)
    shell(c, 4.02, 2.236, -1)
    c.text((0, 3.95), "Rutherford's picture", pos="right", gap=0)

    c.text((8.0, 3.95), "what was counted: one dot, one flash", pos="right", gap=0)
    r = 1.38
    for i, (a, name) in enumerate(((22.5, "22.5°"), (60, "60°"), (150, "150°"))):
        x, y = 9.4 + 3.05 * i, 1.95
        c.circle((x, y), r, color="muted", width=0.9, fill="white", layer=BACK)
        n = NUMBER[a]
        pts = dots_in_circle(n, r, 4 + i, 0.066 if n > 100 else 0.3)
        c.points([(x + p, y + q) for p, q in pts], color=GLOW, r=0.8)
        c.text((x, y - r), name, pos="below", gap=3)
        c.text((x, y - r - 0.48), f"{n}", pos="below", gap=3, color=GLOW)
