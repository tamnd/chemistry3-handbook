"""E3, Chapter 12, fig:mbc-lab-cards. The 24 cards of a glucose and the four extra cards of oxygen."""

from _e3_12 import (
    FULL,
    dashed,
    figure,
    page,
    tint,
    words,
)


@figure("e3-12-lab-atom-cards", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Square cards with letters. Above lie six cards with C, twelve with H and six with O. Below, apart from them, lie four "
            "more cards with O in two pairs.")
def lab_atom_cards(c):
    page(c, FULL, 2.7)
    C, HY, O = "#374151", "#0369A1", "#B91C1C"
    def card(x, y, letter, color):
        c.rounded_rect(x - 0.36, y - 0.36, x + 0.36, y + 0.36, 0.06, fill=tint(color, 0.85), color=color, width=1.1)
        c.text((x, y), letter, pos="center", gap=0, color=color)
    for r, (letter, color, n) in enumerate((("C", C, 6), ("H", HY, 12), ("O", O, 6))):
        for k in range(n):
            card(1.0 + 0.86 * k, 5.45 - 0.95 * r, letter, color)
    words(c, 6.4, 5.45, "6 C", "right", C)
    words(c, 11.1, 4.5, "12 H", "right", HY)
    words(c, 6.4, 3.55, "6 O", "right", O)
    words(c, 6.73, 6.3, "one glucose: 24 cards")
    dashed(c, (0.5, 2.7), (12.96, 2.7))
    for x in (1.0, 1.72, 3.2, 3.92):
        card(x, 1.35, "O", O)
    words(c, 4.8, 1.55, "two pairs of oxygen from the air,", "right")
    words(c, 4.8, 1.1, "for the last step", "right", "mutedtext")
