"""S15, Chapter 4, fig:kar-paper-lab-cards. Three of the eight cards of the lab with empty places."""

from _s15 import GREY, MARK, STRUT, page
from _s15_04 import card

from chb.figlib import FULL, figure


@figure("s15-04-paper-lab-cards", size=(FULL, 2.0), kind="drawing",
        alt="Three cards. Water: 1 g of hydrogen with 8 g of oxygen, and empty lines for the old list and the new list. Methane: 1 g of hydrogen with 3 g of carbon, with the same empty lines. Card A: 1 L of hydrogen and 1 L of chlorine give 2 L of hydrogen chloride, with four empty boxes.")
def cards(c):
    page(c, FULL, 2.0)
    for x, name, a, b in ((2.2, "water", "1 g of hydrogen", "8 g of oxygen"), (6.65, "methane", "1 g of hydrogen", "3 g of carbon")):
        card(c, x, 2.55, 4.1, 4.5, colour=GREY)
        for y, t in ((4.35, name), (3.65, a), (3.23, f"with {b}")):
            c.text((x, y), STRUT + t, color=MARK if t == name else "ink")
        for y, t in ((2.0, "old list:"), (1.1, "new list:")):
            c.text((x - 1.7, y), STRUT + t, pos="right")
            c.segment((x - 0.1, y - 0.15), (x + 1.7, y - 0.15), color="muted", width=0.7, dash="dotted")
    x = 11.1
    card(c, x, 2.55, 4.3, 4.5, colour=GREY)
    for y, t in ((4.35, "card A"), (3.65, "1 L of hydrogen and"), (3.23, "1 L of chlorine give"), (2.81, "2 L of hydrogen chloride")):
        c.text((x, y), STRUT + t, color=MARK if t == "card A" else "ink")
    a = 0.72
    for k, u in enumerate((9.17, 10.17, 11.52, 12.32)):
        c.rounded_rect(u, 1.0, u + a, 1.0 + a, 0.02, width=0.9)
        if k == 1:
            c.arrow((u + a + 0.08, 1.0 + a / 2), (11.44, 1.0 + a / 2), width=1.0)
    c.text((10.03, 1.0 + a / 2), "+")
