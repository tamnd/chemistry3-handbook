"""S13, Chapter 8, fig:men-problem-wrong-card. A card for calcium with two mistakes: the oxide, and the density a thousand times too small."""

from _s13 import page
from _s13_08 import f
from _s13_cards import card

from chb.figlib import figure

CA = card("Ca")
assert CA.density == 1.53


@figure("s13-08-problem-wrong-card", size=(2.6, 1.9), kind="drawing",
        alt="A card with the mass 40.08, the look silver-white metal, the density 0.0015, the oxide E2O and the chloride ECl2.")
def wrong(c):
    page(c, 2.6, 1.9)
    x, y, w, h = 0.9, 0.25, 4.8, 4.3
    c.rounded_rect(x, y, x + w, y + h, 0.12, color="ink", width=1.1, fill="#FFFDF5")
    c.label((x + w / 2, y + h - 0.6), f"{CA.mass:.2f}", pos="center", size="large")
    c.text((x + w / 2, y + 2.8), "silver-white metal")
    c.segment((x + 0.3, y + 2.35), (x + w - 0.3, y + 2.35), color="muted", width=0.5)
    for k, (word, value) in enumerate((("density in g/cm³", "0.0015"), ("oxide", f("E2O")), ("chloride", f("ECl2")))):
        c.text((x + 0.3, y + 1.85 - 0.62 * k), word, pos="right", gap=0, size="footnotesize", color="mutedtext")
        c.label((x + w - 0.3, y + 1.85 - 0.62 * k), value, pos="left", gap=0)
