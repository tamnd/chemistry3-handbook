"""P4, Chapter 12, fig:cro-seven. From the viscosity of water to the limit, in three lines with the units."""

from _p4_12 import ETA, FULL, KD, RT, WAY, card, page, way

from chb.figlib import figure


@figure("p4-12-seven-billion", size=(FULL, 2.2), kind="drawing",
        alt="Three lines one below the other. First the viscosity of water at 25 °C, 8.90 times ten to the minus four pascal seconds. Then 8 R T over "
            "3 eta, which is 7.4 times ten to the sixth cubic metres per mole and second. Then the same in litres, 7.4 times ten to the ninth.")
def seven(c):
    page(c, FULL, 2.2)
    assert round(ETA * 1e4, 2) == 8.90 and round(8 * RT / (3 * ETA) / 1e6, 1) == 7.4 and round(KD / 1e9, 1) == 7.4
    rows = ((4.65, "the liquid", r"\eta = 8.90 \times 10^{-4}\ \mathrm{Pa\,s}"),
            (2.8, "the law", r"k_\mathrm{D} = \dfrac{8RT}{3\eta} = \dfrac{8 \times 8.314 \times 298.15}{3 \times 8.90 \times 10^{-4}} = 7.4 \times 10^{6}\ \mathrm{m^3\,mol^{-1}\,s^{-1}}"),
            (0.95, "in litres", r"k_\mathrm{D} = 7.4 \times 10^{9}\ \mathrm{L\,mol^{-1}\,s^{-1}}"))
    for i, (y, words, tex) in enumerate(rows):
        card(c, 2.4, y - 0.65, 13.3, y + 0.65, color=WAY if i == 2 else "muted")
        c.text((0.2, y), words, pos="right", gap=0, color="muted")
        c.label((7.85, y), tex, pos="center", color=WAY if i == 2 else "ink")
    for y, words in ((3.72, ""), (1.87, r"\times\,1000\ \mathrm{L/m^3}")):
        way(c, (7.85, y + 0.22), (7.85, y - 0.24), width=1.2)
        if words:
            c.label((8.05, y), words, pos="right", gap=0, color="muted", size="footnotesize")
