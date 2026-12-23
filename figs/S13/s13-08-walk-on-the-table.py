"""S13, Chapter 8, fig:men-walk-on-the-table. Four steps from germanium. The moving figure is interactive/walk-on-the-table."""

from _s13 import page
from _s13_08 import slip
from _s13_cards import card

from chb.figlib import FULL, figure

CROSS = (("Si", 0, 1, "RO2", 4), ("Ga", -1, 0, "R2O3", 3), ("Ge", 0, 0, "RO2", 4), ("As", 1, 0, "R2O5", 5), ("Sn", 0, -1, "RO2", 4))


@figure("s13-08-walk-on-the-table", size=(FULL, 2.8), kind="drawing",
        alt="Germanium, 32, in the middle, with the pattern RO2. On the left gallium, 31, with R2O3. On the right arsenic, 33, with R2O5. Above silicon, "
            "14, and below tin, 50, both with RO2 and in the same colour. The arrows say: one proton less, one proton more, 18 protons less, 18 "
            "protons more.")
def walk(c):
    page(c, FULL, 2.8)
    w, h, mx, my = 1.7, 1.75, 6.73, 3.55
    for s, i, j, pattern, family in CROSS:
        slip(c, mx + 3.9 * i - w / 2, my + 2.4 * j - h / 2, s, top=str(card(s).Z), low=pattern, w=w, h=h, family=family, width=1.8 if s == "Ge" else 0.9)
    for s in (-1, 1):
        c.arrow((mx + s * 1.0, my), (mx + s * 2.9, my), color="ink", width=1.4)
        c.arrow((mx, my + s * 0.92), (mx, my + s * 1.46), color="ink", width=1.4)
        c.text((mx + s * 1.95, my + 0.55), "1 proton", size="footnotesize")
        c.text((mx + s * 1.95, my + 0.25), "more" if s > 0 else "less", size="footnotesize")
    c.text((mx + 1.2, my + 2.4), "same family, 18 protons less", pos="right", gap=0, size="footnotesize")
    c.text((mx + 1.2, my - 2.4), "same family, 18 protons more", pos="right", gap=0, size="footnotesize")
    c.text((mx - 1.2, my + 2.4), "period 3", pos="left", gap=0, size="footnotesize", color="mutedtext")
    c.text((mx - 1.2, my - 2.4), "period 5", pos="left", gap=0, size="footnotesize", color="mutedtext")
    c.text((0.9, my), "period 4", pos="center", size="footnotesize", color="mutedtext")
