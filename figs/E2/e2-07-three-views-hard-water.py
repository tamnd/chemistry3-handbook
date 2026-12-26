"""E2, Chapter 7: the crust in a kettle, the ions in the water, and the equation."""

from _e2_07 import BLUE, FILL, FINE, FULL, GREY, INK, WATER, bead, card, figure, gas, page, tint, words

H = 2.75


@figure("e2-07-three-views-hard-water", size=(FULL, H), kind="three-views",
        alt="Three cards. The first shows a kettle cut open, with water and a white crust on its floor. The second shows calcium ions and twice as many hydrogencarbonate ions among pale water. The third has the equation: calcium carbonate, carbon dioxide and water on the left, a calcium ion and two hydrogencarbonate ions on the right, with a red arrow to the left named hot and a blue arrow to the right named cold, with much carbon dioxide.")
def draw(c):
    page(c, FULL, H)
    X = (2.25, 6.73, 11.21)
    for x, name in zip(X, ("what you see", "what the particles are", "what we write"), strict=True):
        card(c, x - 2.12, 0.1, x + 2.12, 6.15)
        words(c, x, 6.55, name)
    x, y = 1.0, 1.3
    body = [(x, y), (x + 2.7, y), (x + 2.35, y + 2.8), (x + 0.35, y + 2.8)]
    c.polygon([(x + 0.02, y), (x + 2.68, y), (x + 2.45, y + 1.9), (x + 0.25, y + 1.9)], fill=tint(BLUE, 0.5), color=None, layer=FILL)
    c.polygon([(x + 0.05, y + 0.02), (x + 2.65, y + 0.02), (x + 2.6, y + 0.4)] + [(x + 2.6 - 0.25 * k, y + 0.27 + 0.07 * (k % 2)) for k in range(1, 11)], fill="white", color=GREY, width=0.8)
    c.path(body, closed=True, color=INK, width=1.6)
    c.path([(x + 0.12, y + 1.75), (x - 0.42, y + 2.55), (x - 0.2, y + 2.65), (x + 0.24, y + 2.2)], color=INK, width=1.4)
    c.path([(x + 0.7, y + 2.8), (x + 0.85, y + 3.45), (x + 1.85, y + 3.45), (x + 2.0, y + 2.8)], color=INK, width=2.6)
    words(c, 2.35, 5.35, "a kettle, cut open", size=FINE)
    words(c, 2.35, 2.45, "water", WATER, size=FINE)
    c.segment((2.35, 0.95), (2.35, 1.45), color="muted", width=0.6)
    words(c, 2.35, 0.65, "a white crust", size=FINE)
    c.rounded_rect(4.85, 0.95, 8.61, 5.85, 0.1, fill=tint(BLUE, 0.72), color=None, layer=FILL)
    for a, b in ((5.55, 5.15), (7.55, 3.95), (5.7, 2.25)):
        bead(c, a, b, "Ca", 0.36)
    for a, b, t in ((6.95, 5.2, 10), (8.05, 4.85, 100), (6.1, 3.95, -60), (7.95, 2.75, 45), (6.85, 2.85, 200), (7.3, 1.6, 20)):
        gas(c, a, b, "HCO3-", r=0.17, turn=t)
    words(c, 6.73, 0.55, "two HCO₃⁻ for one Ca²⁺", size=FINE)
    c.text((11.21, 5.05), r"$\mathsf{CaCO_3 + CO_2 + H_2O}$")
    c.text((11.21, 1.75), r"$\mathsf{Ca^{2+} + 2\,HCO_3^-}$")
    c.arrow((10.45, 2.2), (10.45, 4.55), color="#B91C1C", width=2.0)
    c.arrow((11.95, 4.55), (11.95, 2.2), color=WATER, width=2.0)
    words(c, 10.3, 3.4, "hot", "#B91C1C", pos="left")
    words(c, 12.1, 3.6, "much", WATER, pos="right")
    words(c, 12.1, 3.15, "CO₂", WATER, pos="right")
    words(c, 11.21, 0.55, "both ways at once", size=FINE)
