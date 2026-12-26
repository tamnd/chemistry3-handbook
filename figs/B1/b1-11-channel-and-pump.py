"""B1, Chapter 11, fig:lip-doors. A channel, a carrier and a pump in one sheet."""

import numpy as np
from _b1 import page
from _b1_11 import COLD, EDGE, GREY, HEAD, ION, PROTEIN, SEA, TAIL, arrow, heading, polar, say, sheet, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.35
Y, HALF = 4.6, 1.05


def dot(c, p, ink):
    c.circle(p, 0.14, color=ink, width=1.0, fill=tint(ink, 0.45))


def sugar(c, p, r=0.2):
    c.polygon([np.asarray(p, float) + polar(60 * k, r) for k in range(6)], color=HEAD, width=1.0, fill=tint(HEAD, 0.5))


def part(c, pts):
    c.polygon(pts, color=PROTEIN, width=1.2, fill=tint(PROTEIN, 0.65))


@figure("b1-11-channel-and-pump", size=(FULL, H), kind="drawing",
        alt="One sheet with three proteins, outside above and inside below. A channel: two halves with a narrow gap, ions in a row, many above and few below, a million in a second or more. A carrier: open to the top with one sugar in its pocket, many sugars above and few below, about 100 in a second. A pump: three sodium ions go up and two potassium ions go down, and one ATP pays.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.1, 1.75), (13.36, 1.75), (13.36, 7.6), (0.1, 7.6)], color=None, fill=SEA, layer=FILL)
    c.polygon([(0.1, Y - HALF), (13.36, Y - HALF), (13.36, Y + HALF), (0.1, Y + HALF)], color=None, fill=tint(TAIL, 0.88))
    a, b, d = 2.35, 6.75, 11.1
    for x0, x1, s in ((0.35, a - 1.0, 1), (a + 1.0, b - 1.05, 2), (b + 1.05, d - 1.05, 3), (d + 1.05, 13.1, 4)):
        sheet(c, x0, x1, Y, half=HALF, step=0.42, r=0.16, soft=0.04, seed=s)
    t, u = Y + HALF + 0.3, Y - HALF - 0.3
    c.polygon([(a - 0.8, u), (a + 0.8, u), (a + 0.8, t), (a - 0.8, t)], color=None, fill=SEA)
    c.polygon([(b - 0.42, Y - 0.12), (b + 0.42, Y - 0.12), (b + 0.42, t), (b - 0.42, t)], color=None, fill=SEA)
    for s in (1, -1):
        part(c, [(a + s * 0.8, t), (a + s * 0.45, t), (a + s * 0.2, Y + 0.45), (a + s * 0.2, Y - 0.45), (a + s * 0.45, u), (a + s * 0.8, u)])
    for y in (Y + 1.0, Y + 0.5, Y + 0.05, Y - 0.4, Y - 0.95):
        dot(c, (a, y), ION)
    for q in ((0.6, 6.9), (1.2, 6.5), (1.75, 7.1), (2.35, 6.55), (2.8, 7.15), (3.35, 6.6), (3.75, 7.1), (1.0, 7.25)):
        dot(c, q, ION)
    for q in ((1.5, 2.7), (3.1, 2.5)):
        dot(c, q, ION)
    part(c, [(b - 0.85, t), (b - 0.42, t), (b - 0.3, Y + 0.1), (b, Y - 0.12), (b + 0.3, Y + 0.1), (b + 0.42, t), (b + 0.85, t), (b + 0.85, u), (b - 0.85, u)])
    sugar(c, (b, Y + 0.32), 0.24)
    for q in ((5.2, 6.7), (5.9, 7.1), (6.6, 6.75), (7.3, 7.15), (7.9, 6.65), (8.4, 7.1)):
        sugar(c, q)
    sugar(c, (6.0, 2.6))
    arrow(c, (b + 0.55, Y + 0.3), (b + 0.55, Y - 0.95), "ink", 1.1)
    part(c, [(d - 0.85, t), (d + 0.85, t), (d + 0.85, u), (d - 0.85, u)])
    for k in range(3):
        dot(c, (d - 0.55 + 0.35 * k, t + 0.95), EDGE)
    arrow(c, (d - 0.2, u + 0.35), (d - 0.2, t + 0.65), EDGE, 1.3)
    say(c, d - 0.8, t + 0.95, r"3 $\mathrm{Na^+}$", EDGE, "left")
    for k in range(2):
        dot(c, (d + 0.25 + 0.35 * k, u - 0.65), COLD)
    arrow(c, (d + 0.42, t - 0.35), (d + 0.42, u - 0.4), COLD, 1.3)
    say(c, d + 0.85, u - 0.65, r"2 $\mathrm{K^+}$", COLD, "right")
    say(c, d - 0.75, u - 0.65, "ATP", "ink", "left")
    arrow(c, (d - 0.7, u - 0.55), (d - 0.3, u + 0.05), "ink", 1.0)
    say(c, 0.25, 6.05 - 0.02, "", GREY, "right")
    say(c, 13.2, 7.25, "outside", GREY, "left")
    say(c, 13.2, 2.05, "inside", GREY, "left")
    for x, name, words in ((a, "channel", r"$10^6$ in a second, or more"), (b, "carrier", "about 100 in a second"), (d, "pump", "for each ATP")):
        heading(c, x, 8.1, name, PROTEIN)
        say(c, x, 1.25, words)
    for x, words in ((a, "downhill"), (b, "downhill"), (d, "uphill")):
        say(c, x, 0.6, words, GREY)
