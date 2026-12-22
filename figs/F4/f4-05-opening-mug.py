"""F4, Chapter 5, fig:ske-opening. A mug with the skeleton of caffeine, and the molecule with all its 24 atoms."""

import math

from _f4_skel import page, skeleton, tint, whole

from chb.figlib import FULL, figure, molecules

CAFFEINE = molecules.structure("structures/caffeine.yaml")
assert CAFFEINE.counts == {"C": 8, "H": 10, "N": 4, "O": 2} and sum(CAFFEINE.counts.values()) == 24


@figure("f4-05-opening-mug", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="A mug with a line drawing of caffeine on it: a ring of six sides and a ring of five sides, four letters N, two "
            "letters O, and no letter C or H. Beside the mug stands the same molecule with a letter for each of its 24 "
            "atoms: eight C, ten H, four N and two O.")
def opening_mug(c):
    page(c, FULL, 2.85)
    handle = [(3.9 + 1.55 * math.cos(math.radians(t)) + 1.2, 3.6 + 1.5 * math.sin(math.radians(t))) for t in range(-80, 81, 4)]
    c.path(handle, color="#94A3B8", width=9)
    c.path(handle, color="#F1F5F9", width=6.4)
    foot = [(2.9 + 2.35 * math.cos(math.radians(t)), 0.95 + 0.55 * math.sin(math.radians(t))) for t in range(180, 361, 4)]
    c.path([(0.45, 6.1), *foot, (5.35, 6.1)], closed=True, fill="#F8FAFC", color="#64748B", width=1.2)
    rim = [(2.9 + 2.45 * math.cos(t / 30 * math.pi), 6.1 + 0.42 * math.sin(t / 30 * math.pi)) for t in range(60)]
    c.path(rim, closed=True, fill=tint("#6B3F1D", 0.25), color="#64748B", width=1.2)
    skeleton(c, CAFFEINE, (2.9, 3.05))
    whole(c, CAFFEINE, (10.35, 3.75))
    c.text((10.35, 0.3), "24 atoms, each with its letter")
