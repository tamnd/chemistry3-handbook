"""F2, Chapter 4, fig:wei-air-pushes. 100 g of water and 100 g of steel in air, drawn as cubes in one scale, and the air that each pushes aside."""

from _f2_04 import PUSH, STEEL, WATER, tint
from _f2_04_judge import STEEL_DENSITY, air, water

from chb.figlib import WIDE, figure

V = (100 / water(20), 100 / STEEL_DENSITY)              # mL
AIR = tuple(1000 * v * air(20) for v in V)              # mg
assert round(AIR[0]) == 120 and round(AIR[1]) == 15 and abs(V[0] - 100.2) < 0.05


@figure("f2-04-air-pushes-too", size=(WIDE, 2.7), kind="drawing",
        alt="A balance beam with a cube of water on the left and a much smaller cube of steel on the right, 100 grams each. A large arrow upward at the "
            "water says 120 milligrams, and a small arrow upward at the steel says 15 milligrams. The beam hangs lower on the side of the steel.")
def air_pushes_too(c):
    x, tilt = 5.2, 0.35
    c.view(-10.4, 10.4, -4.2, 7.6)
    c.polygon([(-0.5, -4.0), (0.5, -4.0), (0.12, -1.0), (-0.12, -1.0)], fill=tint(STEEL, 0.5), width=0.8)
    c.path([(-x, -1.0 + tilt), (0, -1.0), (x, -1.0 - tilt)], width=2.4, color=STEEL)
    c.circle((0, -1.0), 0.22, fill="white", width=1.0)
    for s, v, m, colour, words in ((-1, V[0], AIR[0], WATER, "water, 100 g"), (1, V[1], AIR[1], STEEL, "steel, 100 g")):
        a = v ** (1 / 3)
        y = -1.0 - s * tilt
        c.segment((s * x, y), (s * x, y + 0.3), width=2.0, color=STEEL)
        c.rounded_rect(s * x - 3, y + 0.3, s * x + 3, y + 0.5, 0.08, fill=tint(STEEL, 0.4), width=0.8)
        y += 0.5
        c.polygon([(s * x - a / 2, y), (s * x + a / 2, y), (s * x + a / 2, y + a), (s * x - a / 2, y + a)], fill=tint(colour, 0.5), width=1.0)
        n = 1.9 * m / AIR[0]
        c.path([(s * x, y + a + 0.05), (s * x, y + a + 0.05 + max(n, 0.45))], color=PUSH, width=2.2 if m > 50 else 1.1, arrow="->")
        c.text((s * x + 0.3, y + a + 0.3 + n / 2), f"lifted by {m:.0f} mg", pos="right" if s > 0 else "right", color=PUSH, gap=2)
        c.text((s * x, -2.6), words, gap=0)
