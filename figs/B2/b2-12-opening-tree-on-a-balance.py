"""B2, Chapter 12: opening tree on a balance."""

from _b2_12 import LEAF, OXYGEN, arrow, lines, page, tint, words

from chb.figlib import FULL, figure

H = 2.75
SCALE = 1.45 / 1000


@figure("b2-12-opening-tree-on-a-balance", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A balance with two pans at the same height. On the left pan are 1000 kg of dry wood, drawn as a trunk, and above it 1070 kg of oxygen gas that went off. "
            "On the right pan are 600 kg of water and above it 1470 kg of carbon dioxide. Both piles are equally high.")
def balance(c):
    page(c, FULL, H)
    base = 1.75
    c.polygon([(6.35, 0.35), (7.15, 0.35), (6.75, 1.25)], fill="#6B7280", color="#374151", width=0.8)
    c.segment((2.0, 1.25), (11.5, 1.25), color="#374151", width=3)
    for x in (3.4, 10.1):
        c.segment((x, 1.25), (x, base - 0.1), color="#374151", width=2)
        c.segment((x - 1.7, base - 0.05), (x + 1.7, base - 0.05), color="#374151", width=3)

    def block(x, y, kg, colour, name, k=0.75):
        c.rounded_rect(x - 1.35, y, x + 1.35, y + kg * SCALE, 0.1, fill=tint(colour, k), color=colour, width=1.2)
        lines(c, x, y + kg * SCALE / 2, [name, f"{kg} kg"])
        return y + kg * SCALE

    brown = "#92400E"
    y = block(3.4, base, 1000, brown, "dry wood")
    c.polygon([(4.75, base + 0.05), (4.75 + 0.01, base + 1.4)], fill=None, color=brown, width=0.5)
    top = block(3.4, y, 1070, OXYGEN, "O₂", 0.88)
    y = block(10.1, base, 600, "#1D4ED8", "water", 0.85)
    t2 = block(10.1, y, 1470, "#374151", "CO₂", 0.85)
    assert abs(top - t2) < 1e-9
    c.segment((4.9, top), (8.6, top), color="mutedtext", width=0.8, dash="dashed")
    words(c, 6.75, top + 0.22, "equally high", "mutedtext")
    arrow(c, (1.9, top - 0.7), (1.0, top + 0.5), OXYGEN)
    lines(c, 1.0, top + 1.0, ["back into", "the air"], OXYGEN)
    arrow(c, (12.5, top + 0.5), (11.6, top - 0.5), "#374151")
    lines(c, 12.3, top + 1.0, ["out of", "the air"], "#374151")
    lines(c, 12.5, base + 0.45, ["through", "the roots"], "#1D4ED8")
    lines(c, 1.0, base + 0.7, ["this is", "the tree"], LEAF)
