"""A2, Chapter 2, fig:mas-odd-valence. Six atoms with their hooks."""

import math

from _a2_02 import FULL, GREY, STRUT, WRONG, figure, page, tint
from chb.figlib import elements

ATOMS = (("H", 1, 1), ("C", 12, 4), ("O", 16, 2), ("Cl", 35, 1), ("S", 32, 2), ("N", 14, 3))


@figure("a2-02-odd-valence", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Six cards with atoms drawn as balls with hooks. Hydrogen 1 has one hook, both odd. Carbon 12 has four hooks, both even. "
            "Oxygen 16 has two, both even. Chlorine 35 has one, both odd. Sulfur 32 has two, both even. The card of nitrogen has a "
            "thick frame: 14 is even and three hooks are odd.")
def odd_valence(c):
    page(c, FULL, 2.45)
    word = lambda n: "odd" if n % 2 else "even"
    for k, (el, a, hooks) in enumerate(ATOMS):
        x0 = 0.06 + 2.23 * k
        x, y, odd = x0 + 1.08, 4.35, a % 2 != hooks % 2
        c.rounded_rect(x0, 0.1, x0 + 2.16, 6.1, 0.12, color="accent" if odd else GREY, width=2.2 if odd else 0.7, fill=tint("accent", 0.92) if odd else "white")
        for j in range(hooks):
            t = math.radians(90 + 360 * j / hooks if hooks != 2 else 180 * j)
            u, v = math.cos(t), math.sin(t)
            p = [(x + r * u, y + r * v) for r in (0.45, 0.72)]
            mid = (x + 0.83 * u, y + 0.83 * v)
            c.path(p + [(mid[0] + 0.11 * math.cos(t + math.pi - s), mid[1] + 0.11 * math.sin(t + math.pi - s)) for s in [0.25 * i for i in range(1, 19)]],
                   color="ink", width=1.4)
        elements.atom(c, (x, y), el, 0.46)
        c.text((x, 2.6), STRUT + f"mass {a}")
        c.text((x, 2.15), STRUT + word(a), color="accent" if odd else "mutedtext")
        c.text((x, 1.4), STRUT + f"{hooks} hook" + "s" * (hooks > 1))
        c.text((x, 0.95), STRUT + word(hooks), color="accent" if odd else "mutedtext")
        c.text((x, 0.42), STRUT + ("different" if odd else "alike"), color="accent" if odd else "ink")
