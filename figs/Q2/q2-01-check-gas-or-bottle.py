"""Q2, Chapter 1, fig:pln-gas-or-bottle. Six sentences about ethanol to sort into molecule, gas and bottle."""
from _q2_01 import ETHANOL, FILL, FULL, HYBRID, STRUT, card, ethanol, figure, lines, middle, page, tint

WORDS = (("A", "Its energy with the nuclei", "at rest is −154.9 hartree."), ("B", "It boils at 78 °C.",), ("C", "If the molecules fly by themselves", r"at 25 °C, 62\,\% are bent."),
         ("D", "The angle at the oxygen", "atom of this shape is about 108°."), ("E", "It mixes with water", "in every ratio."), ("F", "It takes up infrared light, with", "side lines from the turning."))


@figure("q2-01-check-gas-or-bottle", size=(FULL, 3.0), kind="drawing",
        alt="Six cards with sentences about ethanol. A, its energy with the nuclei at rest. B, it boils at 78 degrees. C, if the molecules fly by themselves at 25 degrees, 62 percent are bent. D, the angle at the oxygen atom in this shape. "
            "E, it mixes with water in every ratio. F, it takes up infrared light, with side lines from the turning. Below stand three pictures: one molecule, a gas, a bottle.")
def sort(c):
    page(c, FULL, 3.0)
    for i, (key, *words) in enumerate(WORDS):
        x, y = 0.15 + 6.65 * (i % 2), 6.75 - 1.5 * (i // 2)
        card(c, x, y - 0.65, x + 6.4, y + 0.65, color="muted")
        c.text((x + 0.4, y), STRUT + key, color=HYBRID)
        lines(c, x + 0.8, y + 0.21 * (len(words) - 1), *words, pos="right", gap=0)
    for x, name in ((2.3, "one molecule"), (6.73, "a gas"), (11.1, "a bottle")):
        card(c, x - 1.3, 0.75, x + 1.3, 2.75, color=HYBRID, fill=tint(HYBRID, 0.95))
        c.text((x, 0.35), STRUT + name, color=HYBRID)
    middle(c, ETHANOL, 12, 15, 0.48, (2.3, 1.75), ethanol())
    for (x, y), turn, twist in (((6.0, 2.25), 20, 120), ((7.45, 1.95), 200, 0), ((6.25, 1.25), 100, 240)):
        middle(c, ETHANOL, turn, 25, 0.22, (x, y), ethanol(twist))
    c.polygon([(10.65, 0.95), (11.55, 0.95), (11.55, 1.75), (10.65, 1.75)], color=None, fill=tint("#3B82F6", 0.75), layer=FILL)
    c.path([(10.95, 2.6), (10.95, 2.25), (10.65, 2.0), (10.65, 0.95), (11.55, 0.95), (11.55, 2.0), (11.25, 2.25), (11.25, 2.6)], color="ink", width=1.3)
