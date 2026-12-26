"""B2, Chapter 12: the antenna and the centre."""

import math

from _b2_12 import BLUE, ELECTRON, LEAF, SUN, arrow, electron, lines, page, photon, tint, words

from chb.figlib import FULL, figure

H = 2.6
WAY = ((-3, 1), (-2, 1), (-2, 0), (-1, 0), (0, 0))


@figure("b2-12-antenna-to-centre", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A field of green discs. A photon meets a disc at the left. Arrows go from disc to disc to a dark disc in the middle, the centre. From there an electron goes to the "
            "right to a neighbour.")
def antenna(c):
    page(c, FULL, H)

    def at(i, j):
        return 5.2 + 0.98 * i + 0.49 * (j % 2), 3.45 + 0.85 * j

    for j in range(-2, 3):
        for i in range(-4, 4):
            x, y = at(i, j)
            if math.hypot((x - 5.2) / 3.7, (y - 3.45) / 2.7) < 1.0 and (i, j) != (0, 0):
                on = (i, j) in WAY
                c.circle((x, y), 0.3, fill=tint(LEAF, 0.35 if on else 0.75), color=LEAF, width=1.3 if on else 0.8)
    x, y = at(0, 0)
    c.circle((x, y), 0.36, fill="#14532D", color="#14532D", width=1.2)
    for a, b in zip(WAY, WAY[1:]):
        (p, q), (r, s) = at(*a), at(*b)
        d = math.hypot(r - p, s - q)
        arrow(c, (p + 0.2 * (r - p) / d, q + 0.2 * (s - q) / d), (r - 0.24 * (r - p) / d, s - 0.24 * (s - q) / d), "#7C2D12", 1.8)
    p = at(*WAY[0])
    photon(c, (p[0] - 1.3, p[1] + 1.35), (p[0] - 0.2, p[1] + 0.28), SUN)
    lines(c, 1.3, 6.0, ["one photon"], SUN)
    c.segment((9.2, 0.7), (9.2, 6.2), color="light", width=0.8, dash="dashed")
    c.circle((10.5, y), 0.42, fill="#14532D", color="#14532D", width=1.2)
    words(c, 10.5, y - 0.75, "centre")
    c.rounded_rect(12.0, y - 0.38, 12.9, y + 0.38, 0.1, fill=tint(BLUE, 0.88), color=BLUE, width=1.1)
    words(c, 12.45, y - 0.75, "neighbour")
    arrow(c, (11.0, y), (11.9, y), ELECTRON, 1.6)
    electron(c, 11.4, y + 0.22)
    words(c, 11.4, y + 0.58, "electron", ELECTRON)
    lines(c, 11.35, 5.5, ["only here", "a charge moves"], "mutedtext")
    lines(c, 5.2, 0.75, ["the lift is handed on, no electron moves"], "mutedtext")
    lines(c, 11.35, 1.75, [r"$\mathrm{+}$ \quad and \quad $\mathrm{-}$"])
