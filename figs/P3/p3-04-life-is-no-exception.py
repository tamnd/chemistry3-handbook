"""P3, Chapter 4, fig:one-life-is-no-exception. A plant between the hot sun and the cool air."""

import math

from _p3_04 import COLD, ENTROPY, HEAT, STOCK, STRUT, flow, page, say, signed, tint

from chb.figlib import FULL, figure

H = 2.65
SUN, AIR = -1000 / 5800, 1000 / 300
assert (round(SUN, 2), round(AIR, 2)) == (-0.17, 3.33)


@figure("p3-04-life-is-no-exception", size=(FULL, H), kind="drawing",
        alt="Inside a dashed border stand the sun at 5800 kelvin, a small plant and the air at 300 kelvin. 1000 joules go from the sun to the plant and on to the air. The sun loses 0.17 joules per kelvin and the "
            "air gains 3.33.")
def life(c):
    page(c, FULL, H)
    c.rounded_rect(0.1, 1.2, 13.35, 6.6, 0.25, color=STOCK, width=1.1, dash="dashed")
    c.circle((2.2, 4.6), 0.95, color="#B45309", fill=tint("#D97706", 0.45), width=1.2)
    for a in range(0, 360, 30):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((2.2 + 1.12 * u[0], 4.6 + 1.12 * u[1]), (2.2 + 1.4 * u[0], 4.6 + 1.4 * u[1]), color="#B45309", width=1.4)
    say(c, 2.2, 4.8, "sun")
    say(c, 2.2, 4.3, "5800 K")
    green = "#15803D"
    c.path([(6.7, 3.45), (6.68, 4.3), (6.74, 5.2)], color=green, width=2.4)
    for y, s, size in ((4.05, -1, 0.95), (4.3, 1, 1.0), (4.75, -1, 0.75), (4.95, 1, 0.7)):
        leaf = [(k / 10, 0.26 * math.sin(math.pi * k / 10)) for k in range(11)]
        leaf += [(p, -q) for p, q in reversed(leaf)]
        t = math.radians(28)
        c.path([(6.7 + s * size * (p * math.cos(t) - q * math.sin(t)), y + size * (p * math.sin(t) + q * math.cos(t))) for p, q in leaf], closed=True, color=green, fill=tint(green, 0.6),
               width=0.9)
    c.polygon([(6.2, 2.65), (7.2, 2.65), (7.35, 3.45), (6.05, 3.45)], color=STOCK, fill=tint("#A16207", 0.5), width=1.0)
    c.rounded_rect(9.95, 3.5, 13.0, 5.7, 0.3, color=COLD, fill=tint(COLD, 0.85), width=0.9)
    say(c, 11.47, 4.85, "air")
    say(c, 11.47, 4.35, "300 K")
    for a, b in (((3.75, 4.6), (5.5, 4.6)), ((8.0, 4.6), (9.8, 4.6))):
        flow(c, a, b, 1, 1, HEAT, 0.2)
        say(c, (a[0] + b[0]) / 2, 5.05, "1000 J", HEAT, "above", gap=0)
    say(c, 2.2, 1.85, f"${signed(SUN, 2)}$ J/K", ENTROPY, size="large")
    say(c, 6.7, 1.85, "it grows", "mutedtext")
    say(c, 11.47, 1.85, f"${signed(AIR, 2)}$ J/K", ENTROPY, size="large")
    say(c, 6.7, 0.75, "all inside the border together:")
    c.text((6.7, 0.25), STRUT + "above zero", color=ENTROPY)
