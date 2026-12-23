"""Q1, Chapter 13, fig:scf-check-card. The six pushes of HeH+ with one name each, for a question."""
from _q1_13 import HEH, card, num, page

from chb.figlib import figure


@figure("q1-13-check-card", size=(5.0, 1.35), kind="drawing",
        alt="Six small cards with one push each: one one bar one one, 1.3072; two two bar two two, 0.7746; one one bar two two, 0.6057; one two bar one two, 0.1773; one one bar one two, 0.4373; two two bar one two, 0.3118.")
def pushes(c):
    page(c, 5.0, 1.35)
    for i, key in enumerate(("11|11", "22|22", "11|22", "12|12", "11|12", "22|12")):
        x, y = 0.15 + 4.2 * (i % 3), 1.85 - 1.65 * (i // 3)
        card(c, x, y, x + 4.0, y + 1.4, color="muted")
        c.label((x + 1.15, y + 0.7), f"({key})", pos="center")
        c.label((x + 2.9, y + 0.7), num(HEH[key]), pos="center")
