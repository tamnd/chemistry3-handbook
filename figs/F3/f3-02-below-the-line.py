"""F3, Chapter 2, fig:usi-below-the-line. One syrup and six fractions: the sugar on top, six different things below.

100 g of sugar and 100 g of water fill 162 mL (cra2018, page 166).
"""

from _f3_02 import COUNT, GOOD, POINT, SUGAR, WATER, tint

from chb.figlib import FULL, figure

n, w = 100 / SUGAR, 100 / WATER                          # moles of sugar and of water
TILES = (("100 g sugar", "200 g syrup", 100 / 200, "0.500", "0.500", "the shop"), ("100 g sugar", "100 g water", 1.0, "1.00", "1.00", "the cook"),
         ("100 g sugar", "0.162 L syrup", 100 / 0.162, "617", "617 g/L", "the pharmacist"),
         ("0.292 mol sugar", "5.84 mol of all", n / (n + w), "0.0500", "0.0500", "the chemist"),
         ("0.292 mol sugar", "0.162 L syrup", n / 0.162, "1.80", "1.80 mol/L", "for a pipette"),
         ("0.292 mol sugar", "0.100 kg water", n / 0.100, "2.92", "2.92 mol/kg", "for freezing"))
assert f"{n:.3f} {n + w:.2f}" == "0.292 5.84"
for *_, value, bare, _words, _who in TILES:
    assert f"{value:.{len(bare.split('.')[1]) if '.' in bare else 0}f}" == bare


@figure("f3-02-below-the-line", size=(FULL, 2.6), kind="drawing",
        alt="Six fractions in two rows. 100 grams of sugar over 200 grams of syrup is 0.500, the shop. Over 100 grams of water it is 1.00, "
            "the cook. Over 0.162 litres of syrup it is 617 grams for each litre, the pharmacist. 0.292 moles of sugar over 5.84 moles of "
            "all molecules is 0.0500, the chemist. Over 0.162 litres of syrup it is 1.80 moles for each litre. Over 0.100 kilograms of "
            "water it is 2.92 moles for each kilogram.")
def below_the_line(c):
    for k, (top, below, _value, _bare, words, who) in enumerate(TILES):
        x, y = 6.3 * (k % 3), -3.3 * (k // 3)
        colour = GOOD if k < 3 else COUNT
        for y0, text, ink, fill in ((y + 0.1, top, colour, tint(colour, 0.8)), (y - 0.95, below, POINT, "white")):
            c.polygon([(x, y0), (x + 3.3, y0), (x + 3.3, y0 + 0.85), (x, y0 + 0.85)], color=ink, width=0.9, fill=fill)
            c.text((x + 1.65, y0 + 0.42), text, pos="center", color=ink, size="footnotesize")
        c.segment((x - 0.1, y), (x + 3.4, y), width=1.1)
        c.text((x + 3.5, y), f"= {words}", pos="right", gap=0, size="footnotesize")
        c.text((x + 1.65, y - 1.35), who, pos="center", color="muted", size="footnotesize")
