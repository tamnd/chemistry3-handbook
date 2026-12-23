"""S14, Chapter 12, fig:des-sort-the-thirty. The thirty cards after the tests, and the ones that the first guess had put elsewhere."""

import re

from _s14_12 import COLOUR, KINDS, badge, page, tex, thirty, tint

from chb.figlib import FULL, figure

METALS = {"Na", "K", "Mg", "Ca", "Al", "Sn", "Ag", "Hg", "Ga", "Cu", "Fe", "W"}
WORDS = {"molecular": "molecules", "ionic": "ions", "metallic": "metal", "giant": "giant covalent"}


def first_guess(formula):
    """Metal with non-metal: ions. Only metal: metal. Only non-metal: molecules. Silicon counts as a non-metal here."""
    parts = set(re.findall(r"[A-Z][a-z]?", formula))
    if parts <= METALS:
        return "metallic"
    return "ionic" if parts & METALS else "molecular"


@figure("s14-12-sort-the-thirty", size=(FULL, 2.6), kind="drawing",
        alt="Five boxes with cards. Molecules: ten cards, with SnCl4 marked. Ions: eight cards, with NH4Cl marked. Metal: seven cards. Giant covalent: carbon, Si, SiO2 and SiC, "
            "all marked. Not sure: AlCl3, marked. The marked cards are the seven that the first guess had put into another box.")
def sort(c):
    page(c, FULL, 2.6)
    rows, wrong = thirty(), 0
    boxes = {"molecular": (0.1, 3.4, 7.5, 3.0, 4), "ionic": (7.85, 3.4, 5.5, 3.0, 3), "metallic": (0.1, 0.1, 5.35, 2.95, 3), "giant": (5.75, 0.1, 3.9, 2.95, 2),
             "between": (9.95, 0.1, 3.4, 2.95, 1)}
    for kind, (x, y, w, h, n) in boxes.items():
        colour = COLOUR[kind]
        c.rounded_rect(x, y, x + w, y + h, 0.12, color=colour, width=1.1, fill=tint(colour, 0.93))
        if kind in KINDS:
            badge(c, x + 0.5, y + h - 0.38, kind)
        c.text((x + (0.9 if kind in KINDS else 0.2), y + h - 0.38), r"\strut " + WORDS.get(kind, "not sure"), pos="right", gap=1, color=colour)
        here = [r for r in rows if r["kind"] == kind]
        for k, r in enumerate(here):
            moved = first_guess(r["formula"]) != kind
            wrong += moved
            u, v = x + 0.2 + (w - 0.4) / n * (k % n + 0.5), y + h - 1.05 - 0.74 * (k // n)
            half = min(0.78, (w - 0.4) / n / 2 - 0.06)
            c.rounded_rect(u - half, v - 0.29, u + half, v + 0.29, 0.06, color="ink" if moved else "muted", width=1.7 if moved else 0.6, fill="white")
            c.label((u, v), tex(r["formula"]), pos="center", size="footnotesize")
    assert wrong == 7
