"""O1, Chapter 8, fig:sub-clocks-run. Sixty simulated molecules after 30 acts, the still picture of interactive/two-clocks-run. The random numbers
follow the same fixed rule (Park and Miller), so that both show the same molecules."""

import math

from _o1_08 import HAND, TURNED, page, tint, words

from chb.figlib import FULL, figure

N, SEED = 60, 1940 * 7919


def run(acts, rule=1):
    """The hand (1 or -1) and the new iodine (0 or 1) of each molecule. Rule 1: each act turns. Rule 2: half of the acts turn."""
    u, hand, fresh = SEED, [1] * N, [0] * N
    for _ in range(acts):
        u = u * 16807 % 2147483647
        i = u % N
        u = u * 16807 % 2147483647
        if rule == 1 or u % 2 == 0:
            hand[i] = -hand[i]
        fresh[i] = 1
    return hand, fresh


# the same numbers as the checks of the moving figure
for acts, rule, want in ((30, 1, (24, 18)), (60, 2, (36, 22))):
    h, f = run(acts, rule)
    assert (sum(f), h.count(-1)) == want
HANDS, FRESH = run(30)
LEFT = sum(HANDS) / N
assert (LEFT, round(math.exp(-1), 2)) == (0.4, 0.37)


@figure("o1-08-two-clocks-run", size=(FULL, 3.1), kind="drawing",
        alt="Sixty molecules in six rows. Forty-two are blue and have the iodine on the right, eighteen are red and have it on the left. Twenty-four have a "
            "filled, new iodine. Below, two bars: new iodine 40 percent, rotation that is left 40 percent, with a mark at 37 percent for the rule.")
def two_clocks_run(c):
    page(c, FULL, 3.1)
    for i, (h, f) in enumerate(zip(HANDS, FRESH, strict=True)):
        x, y = 1.0 + 1.27 * (i % 10), 7.35 - 0.78 * (i // 10)
        colour = HAND if h > 0 else TURNED
        c.segment((x, y), (x + 0.4 * h, y), color=colour, width=1.4)
        c.circle((x, y), 0.2, fill=colour, color=None)
        c.circle((x + 0.4 * h, y), 0.115, fill=colour if f else "white", color=colour, width=1.0)
    x0, x1 = 4.4, 12.4
    X = lambda q: x0 + (x1 - x0) * q
    for y, name, q in ((2.3, "new iodine", sum(FRESH) / N), (1.45, "rotation that is left", LEFT)):
        words(c, x0 - 0.2, y, name, "ink", "left")
        c.polygon([(x0, y - 0.19), (x1, y - 0.19), (x1, y + 0.19), (x0, y + 0.19)], fill=tint("ink", 0.85), color=None)
        c.polygon([(x0, y - 0.19), (X(q), y - 0.19), (X(q), y + 0.19), (x0, y + 0.19)], fill="mutedtext", color=None)
    c.segment((X(math.exp(-1)), 1.12), (X(math.exp(-1)), 1.78), color=TURNED, width=1.8)
    for q in (0, 0.25, 0.5, 0.75, 1):
        c.text((X(q), 0.8), r"%d\,\%%" % (100 * q))
    words(c, x1, 0.25, "red mark: the rule for many molecules, 37\\,\\%", "mutedtext", "left")
