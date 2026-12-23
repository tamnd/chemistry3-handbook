"""P3, Chapter 4, fig:one-where-to-measure. The fast way and the slow way between the same two states."""

import random

from _p3_04 import BIG, ENTROPY, GREY, HEAT, HIGH, LOW, SAND, SLOW, STOCK, bath, cylinder, flow, page, say, tint

from chb.figlib import FULL, figure

H = 3.2
DS = SLOW / 298.15
assert f"{DS:.2f}" == "5.76" and round(SLOW) == 1718


def flasks(c, x, y, full):
    """Two flasks of the same size with a tap between them."""
    for k in (0, 1):
        c.rounded_rect(x + k * 1.35, y, x + k * 1.35 + 0.95, y + 1.1, 0.2, color=STOCK, width=1.3, fill=tint(HEAT, 0.8 if full else 0.65) if (full or not k) else "white")
    c.segment((x + 0.95, y + 0.55), (x + 1.35, y + 0.55), color=STOCK, width=3.0)
    c.circle((x + 1.15, y + 0.55), 0.13, color=STOCK, fill="white" if full else STOCK, width=1.0)


@figure("p3-04-where-to-measure", size=(FULL, H), kind="drawing",
        alt="Two states, left 12.4 litres and right 24.8 litres at 25 degrees Celsius. The upper way is fast: a gas streams from one flask into an empty one, the heat is zero, and "
            "this gives no number. The lower way is slow: a piston with sand on a bath, the heat is 1718 joules, and the entropy is 5.76 joules per kelvin.")
def ways(c):
    page(c, FULL, H)
    for x, v, name in ((1.05, LOW, "start"), (BIG - 1.05, HIGH, "end")):
        c.rounded_rect(x - 1.0, 3.35, x + 1.0, 4.75, 0.12, color=STOCK, width=1.2, fill=tint(GREY, 0.92))
        say(c, x, 4.35, name)
        say(c, x, 3.8, f"{v:.1f} L, 25 °C", "mutedtext")
    c.path([(1.05, 4.85), (1.05, 6.95), (3.5, 6.95)], color=GREY, width=1.3, arrow="->")
    c.path([(BIG - 3.3, 6.95), (BIG - 1.05, 6.95), (BIG - 1.05, 4.85)], color=GREY, width=1.3, arrow="->")
    flasks(c, 3.75, 6.4, False)
    c.arrow((6.2, 6.95), (6.75, 6.95), color=GREY, width=1.1)
    flasks(c, 6.95, 6.4, True)
    say(c, 6.7, 5.95, "fast: $q = 0$, and this gives no number", "mutedtext")
    c.path([(1.05, 3.25), (1.05, 1.9), (3.5, 1.9)], color=ENTROPY, width=1.6, arrow="->")
    c.path([(BIG - 3.3, 1.9), (BIG - 1.05, 1.9), (BIG - 1.05, 3.25)], color=ENTROPY, width=1.6, arrow="->")
    bath(c, 3.75, 9.7, 0.85, "bath, 298.15 K", True, 0.5)
    rnd = random.Random(5)
    for x, v, n in ((4.75, LOW, 33), (8.0, HIGH, 16)):
        top = cylinder(c, x, 1.55, 1.3, 2.2, 1.2 * v / HIGH, gas=HEAT)
        for k in range(n):
            row, i = divmod(k, 11)
            c.circle((x + (i - 5) * 0.11 + rnd.uniform(-0.02, 0.02), top + 0.06 + row * 0.11), 0.052, color=None, fill=tint(SAND, 0.2))
    c.arrow((5.75, 2.75), (6.95, 2.75), color=ENTROPY, width=1.6)
    flow(c, (6.35, 1.1), (6.35, 2.3), 1, 1, HEAT, 0.13)
    say(c, 6.7, 4.75, "slow: $q = 1718$ J at 298.15 K")
    say(c, 6.7, 4.2, rf"$\Delta S = {DS:.2f}$ J/K", ENTROPY)
