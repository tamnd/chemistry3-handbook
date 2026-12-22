"""F4, Chapter 4, fig:cpx-opening. Three cobalt salts in bottles, and the white solid that silver nitrate makes of each."""

import random

from _f4_cobalt import SALTS, page, tint
from _f4_complex import precipitate

from chb.figlib import FULL, figure

COLOURS = "real"
RND = random.Random(7)
GRAINS = [(RND.random(), RND.random()) for _ in range(34)]


@figure("f4-04-opening-three-cobalts", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three closed bottles with an orange, a purple and a green salt. Their labels say 6, 5 and 4 ammonia for one "
            "cobalt, and 3 chlorine for each. Beside each bottle stands a test tube with a white solid at the bottom. The "
            "solids have the heights 3, 2 and 1.")
def opening_three_cobalts(c):
    page(c, FULL, 2.6)
    unit = 0.62
    for i, (n, word, colour, _, out) in enumerate(SALTS):
        x = 0.35 + 4.4 * i
        c.rounded_rect(x, 1.45, x + 2.2, 4.9, 0.25, fill="white", width=1.3)
        c.rounded_rect(x + 0.1, 1.55, x + 2.1, 2.75, 0.18, fill=colour, color=colour, width=0.6)
        for u, v in GRAINS:
            c.circle((x + 0.24 + 1.72 * u, 1.7 + 0.9 * v), 0.045, n=8, fill=tint(colour, 0.35), color=colour, width=0.3)
        c.rounded_rect(x + 0.3, 4.95, x + 1.9, 5.5, 0.1, fill=tint("#334155", 0.55), width=1.0)
        c.rounded_rect(x + 0.12, 3.0, x + 2.08, 4.65, 0.08, fill="#FFFDF5", color="muted", width=0.7)
        for k, (count, what) in enumerate(((1, "cobalt"), (3, "chlorine"), (n, "ammonia"))):
            c.text((x + 0.3, 4.36 - 0.52 * k), str(count), color="ink" if k < 2 else "#0F6868")
            c.text((x + 0.5, 4.36 - 0.52 * k), what, pos="right", gap=0, color="ink" if k < 2 else "#0F6868")
        c.text((x + 1.1, 1.05), word)
        # the tube: straight walls with a round bottom
        a, b, floor = x + 2.6, x + 3.5, 1.45
        c.polygon([(a, floor), (b, floor), (b, 4.3), (a, 4.3)], fill="#EFF6FF", color="#EFF6FF", width=0.2)
        precipitate(c, a + 0.02, b - 0.02, floor + 0.02, floor + unit * out)
        c.path([(a, 5.4), (a, floor), (b, floor), (b, 5.4)], width=1.3)
        c.segment((a - 0.08, 5.4), (b + 0.08, 5.4), width=1.3)
    c.text((0.35, 0.4), "The same amount of each salt, dissolved, with silver nitrate added.", pos="right", gap=0, color="muted")
