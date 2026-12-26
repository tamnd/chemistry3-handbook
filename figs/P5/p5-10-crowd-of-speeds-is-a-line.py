"""P5, Chapter 10, fig:wid-crowd-line. How the molecules share the speeds along the beam, and the line made of them."""

import math

from _p5_10 import FLY, FULL, GREY, INK, C, K, W, Graph, figure, page, say, says, tint

H, STEP = 3.1, 100
MASS = 27.995 * 1.66053907e-27
S = math.sqrt(K * 298 / MASS)
SHARE = [(v, 500 * (math.erf((v + STEP / 2) / S / math.sqrt(2)) - math.erf((v - STEP / 2) / S / math.sqrt(2)))) for v in range(-900, 901, STEP)]
assert abs(sum(n for _, n in SHARE) - 1000) < 5


@figure("p5-10-crowd-of-speeds-is-a-line", size=(FULL, H), kind="graph",
        alt="Columns that make a bell. Each column is a group of molecules with nearly the same speed along the beam, from minus 900 to 900 metres in a second. The highest column, at rest along the beam, has 133 of 1000 molecules. A second scale below gives the wavenumber that each group takes, from 2142.994 to 2143.006.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.1, 2.6, W - 0.4, 7.0), (-950, 950), (0, 145))
    for v, n in SHARE:
        c.polygon(g.at([(v - 46, 0), (v + 46, 0), (v + 46, n), (v - 46, n)]), color=FLY, fill=tint(FLY, 0.75), width=0.9)
    g.frame((0, 50, 100), [(v, str(v).replace("-", "−")) for v in range(-900, 901, 300)])
    g.names("", "molecules of 1000")
    say(c, W - 0.4, 1.83, "speed along the beam, m/s", pos="left", color=GREY)
    full = 2 * S * math.sqrt(2 * math.log(2))
    half = SHARE[9][1] / 2
    c.segment((g.x(-full / 2), g.y(half)), (g.x(full / 2), g.y(half)), color=INK, width=1.6)
    say(c, g.x(430), g.y(half) + 0.02, f"{round(full)} m/s, or 0.0050 cm⁻¹", pos="right")
    y = 1.05
    c.segment((g.r[0], y), (g.r[2], y), color=GREY, width=1.1)
    for s in (-0.006, -0.004, -0.002, 0, 0.002, 0.004, 0.006):
        x = g.x(-s / 2143 * C)
        c.segment((x, y - 0.08), (x, y + 0.08), color=GREY, width=1.0)
        say(c, x, y - 0.33, f"{2143 + s:.3f}", color=GREY)
    say(c, W - 0.4, 0.25, "wavenumber that the group takes, cm⁻¹", pos="left", color=GREY)
    says(c, 4.6, 6.6, "calculated, 298 K")
