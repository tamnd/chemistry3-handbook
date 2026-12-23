"""P3, Chapter 5, fig:low-who. Six crystals, two questions and the rest."""

import math
import random

from _p3_05 import CARBON, CHLORINE, ENTROPY, NITROGEN, OXYGEN, PROTON, STEEL, ball, page, rect, rod, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def layer(c, x, y, kind, rng):
    """A piece of a layer of 4 by 2 molecules with its middle at (x, y)."""
    for j in range(2):
        for i in range(4):
            p = (x - 1.35 + 0.9 * i, y - 0.42 + 0.84 * j)
            lean = math.radians(35 if j else -35)
            back = math.pi if rng.random() < 0.5 else 0.0
            if kind == "Ar":
                ball(c, *p, 0.3, STEEL)
            elif kind == "H2O":
                a = rng.choice((0, 1, 2, 3)) * math.pi / 2 + math.pi / 4
                for d in (-0.9, 0.9):
                    ball(c, p[0] + 0.27 * math.cos(a + d), p[1] + 0.27 * math.sin(a + d), 0.12, PROTON)
                ball(c, *p, 0.21, OXYGEN)
            elif kind == "CO":
                rod(c, *p, lean + back, (CARBON, OXYGEN), 0.18, 0.32)
            elif kind == "NNO":
                rod(c, *p, lean + back, (NITROGEN, OXYGEN), 0.16, 0.46, middle=NITROGEN)
            elif kind == "N2":
                rod(c, *p, lean, (NITROGEN, NITROGEN), 0.18, 0.32)
            else:
                u = lean + (math.pi if (i + j) % 2 else 0.0)
                rod(c, *p, u, (PROTON, CHLORINE), 0.17, 0.32)


@figure("p3-05-who-keeps-a-rest", size=(FULL, 3.55), aspect="auto", kind="particles",
        alt="Six panels. Ice, carbon monoxide and laughing gas: another way looks different and costs little, and the rests are 3.4, 4.6 and 6. Hydrogen chloride: another way looks different and costs much, no rest. Nitrogen "
            "and argon: there is no other way that looks different, no rest.")
def who(c):
    page(c, FULL, 3.55)
    rng = random.Random(6)
    data = (("ice", "H2O", "yes", "no", "3.4"), ("carbon monoxide", "CO", "yes", "no", "4.6"), ("laughing gas", "NNO", "yes", "no", "6"),
            ("hydrogen chloride", "HCl", "yes", "yes", "0"), ("nitrogen", "N2", "no", "", "0"), ("argon", "Ar", "no", "", "0"))
    for k, (name, kind, looks, costs, rest) in enumerate(data):
        x, y = 2.25 + 4.48 * (k % 3), 4.65 if k < 3 else 0.12
        keeps = rest != "0"
        rect(c, x - 2.12, y, x + 2.12, y + 4.2, tint(ENTROPY, 0.92) if keeps else "white", ENTROPY if keeps else "muted", 0.9)
        words(c, x, y + 3.85, name)
        layer(c, x, y + 2.7, kind, rng)
        words(c, x - 1.95, y + 1.55, f"looks different: {looks}", "mutedtext", pos="right", size="footnotesize")
        words(c, x - 1.95, y + 1.05, f"costs much: {costs or 'no other way'}", "mutedtext", pos="right", size="footnotesize")
        words(c, x, y + 0.42, f"rest {rest}", ENTROPY if keeps else "ink")
