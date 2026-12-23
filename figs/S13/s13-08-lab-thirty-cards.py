"""S13, Chapter 8, fig:men-lab-thirty-cards. The front of six of the thirty cards of the lab."""

from _s13 import page
from _s13_08 import f
from _s13_08_deck import DECK

from chb.figlib import FULL, figure

SHOWN = ("Li", "Cl", "Ge", "Te", "Pb", "C")


@figure("s13-08-lab-thirty-cards", size=(FULL, 3.5), kind="drawing",
        alt="Six cards of paper, each with a number in the corner, a mass, a look, a density, an oxide and a chloride, and no name: card "
            + ", ".join(f"{DECK[s].number} with the mass {DECK[s].mass}" for s in SHOWN) + ".")
def cards(c):
    page(c, FULL, 3.5)
    w, h = 4.1, 4.05
    for i, s in enumerate(SHOWN):
        d, x, y = DECK[s], 0.2 + 4.45 * (i % 3), 4.6 - 4.4 * (i // 3)
        c.rounded_rect(x, y, x + w, y + h, 0.12, color="ink", width=1.0, fill="#FFFDF5")
        c.label((x + w - 0.35, y + h - 0.35), str(d.number), pos="center", size="footnotesize", color="mutedtext")
        c.label((x + w / 2, y + h - 0.6), d.mass, pos="center", size="large")
        c.text((x + w / 2, y + 2.65), d.look)
        c.segment((x + 0.3, y + 2.25), (x + w - 0.3, y + 2.25), color="muted", width=0.5)
        for k, (word, value) in enumerate((("density", d.density), ("oxide", d.oxide), ("chloride", d.chloride))):
            yy = y + 1.8 - 0.62 * k
            c.text((x + 0.3, yy), word, pos="right", gap=0, size="footnotesize", color="mutedtext")
            c.label((x + w - 0.3, yy), (f(value) if value[0] == "E" else value) if value else r"\text{none}", pos="left", gap=0)
