"""P3, Chapter 4, fig:one-ice-in-water. The entropy account of ice in warm water."""

import math

from _p3_04 import BIG, COLD, ENTROPY, GREY, HEAT, STOCK, WATER, ZERO, cup, page, say, signed, tint

from chb.figlib import FULL, figure

H = 2.75
C = 4.18                                                             # J/(g K), water
MELT = 50 * 333.6
END = (200 * C * 40 - MELT) / (250 * C)
PARTS = (MELT / ZERO, 50 * C * math.log((ZERO + END) / ZERO), 200 * C * math.log((ZERO + END) / (ZERO + 40)))
assert round(END, 1) == 16.0 and [round(x, 1) for x in PARTS] == [61.1, 11.9, -66.5] and round(sum(PARTS), 2) == 6.44


@figure("p3-04-ice-in-water", size=(FULL, H), kind="graph",
        alt="A cup with pieces of ice in water, and a chain of bars. Melting the ice adds 61.1 joules per kelvin, warming its water 11.9 more. Cooling the warm water takes away 66.5. "
            "What is left is 6.4 joules per kelvin.")
def account(c):
    page(c, FULL, H)
    cup(c, 1.5, 1.7, 1.75, "water", 0.8, handle=False)
    for dx, dy, r in ((-0.6, 3.25, 0), (0.05, 3.33, 0.2), (0.62, 3.22, -0.15)):
        a = 0.26
        c.polygon([(1.5 + dx + a * (p * math.cos(r) - q * math.sin(r)), dy + a * (p * math.sin(r) + q * math.cos(r))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
                  fill="white", color=WATER, width=1.0)
    say(c, 1.5, 1.25, "50 g of ice, 0 °C")
    say(c, 1.5, 0.8, "200 g of water, 40 °C")
    y0, k, w = 1.0, 0.066, 1.5
    x = [4.95 + i * 2.35 for i in range(4)]
    level = 0
    for i, (v, col, name) in enumerate(zip(PARTS, (COLD, COLD, HEAT), ("ice melts", "melt warms", "water cools"), strict=True)):
        a, b = y0 + level * k, y0 + (level + v) * k
        c.polygon([(x[i] - w / 2, a), (x[i] + w / 2, a), (x[i] + w / 2, b), (x[i] - w / 2, b)], fill=tint(col, 0.5), color=col, width=0.9)
        say(c, x[i], (a + b) / 2, f"${signed(v)}$")
        say(c, x[i], y0, name, "mutedtext", "below", gap=4)
        c.segment((x[i] + w / 2, b), (x[i + 1] - w / 2, b), color=GREY, width=0.7, dash="dashed")
        level += v
    c.polygon([(x[3] - w / 2, y0), (x[3] + w / 2, y0), (x[3] + w / 2, y0 + level * k), (x[3] - w / 2, y0 + level * k)], fill=tint(ENTROPY, 0.4), color=ENTROPY, width=1.0)
    say(c, x[3], y0 + level * k, f"${signed(level)}$", ENTROPY, "above", gap=3, size="large")
    say(c, x[3], y0, "sum", ENTROPY, "below", gap=4)
    c.segment((3.7, y0), (BIG, y0), color=STOCK, width=0.9)
    say(c, 3.9, 6.45, "entropy, J/K", "mutedtext", "right", gap=0)
