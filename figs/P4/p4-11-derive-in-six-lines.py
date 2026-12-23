"""P4, Chapter 11, fig:hel-derive-in-six-lines. The derivation of the law of an enzyme as a map."""

from _p4_11 import BACK, FORWARD, FULL, HIDDEN, card, page, tint, way

from chb.figlib import figure

ROWS = (("one balance", "k_1[\\mathrm{E}][\\mathrm{S}] = (k_{-1}+k_2)[\\mathrm{ES}]", HIDDEN),
        ("one count", "[\\mathrm{E}] = [\\mathrm{E}]_0 - [\\mathrm{ES}]", BACK), ("one rate", "r = k_2[\\mathrm{ES}]", FORWARD))


@figure("p4-11-derive-in-six-lines", size=(FULL, 2.3), kind="drawing",
        alt="On the left three cards under each other: one balance, one count, one rate, each with its equation. Arrows go from the first two to a "
            "card with the pair ES, and from there and from the third card to a card with the law.")
def maps(c):
    page(c, FULL, 2.3)
    for i, (words, eq, colour) in enumerate(ROWS):
        y = 4.0 - 1.95 * i
        card(c, 0.08, y, 5.35, y + 1.7, color=colour, fill=tint(colour, 0.92), width=1.0)
        c.text((0.3, y + 1.28), words, pos="right", gap=0, color=colour)
        c.label((2.7, y + 0.5), eq, pos="center")
    card(c, 6.4, 2.85, 13.36, 4.9)
    c.text((6.6, 4.5), "how many are full", pos="right", gap=0, color="muted")
    c.label((9.9, 3.65), "[\\mathrm{ES}] = [\\mathrm{E}]_0\\,\\frac{[\\mathrm{S}]}{K_\\mathrm{M}+[\\mathrm{S}]}", pos="center")
    card(c, 6.4, 0.1, 13.36, 2.15, color=FORWARD, fill=tint(FORWARD, 0.9), width=1.2)
    c.text((6.6, 1.75), "the law", pos="right", gap=0, color=FORWARD)
    c.label((9.9, 0.9), "r_0 = \\frac{r_\\mathrm{max}[\\mathrm{S}]_0}{K_\\mathrm{M}+[\\mathrm{S}]_0}", pos="center")
    way(c, (5.4, 4.85), (6.32, 4.3), width=1.3)
    way(c, (5.4, 2.9), (6.32, 3.45), width=1.3)
    way(c, (5.4, 0.95), (6.32, 0.95), width=1.3)
    way(c, (9.9, 2.8), (9.9, 2.22), width=1.3)
