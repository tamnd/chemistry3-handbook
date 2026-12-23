"""S14, The milestone, fig:s14-ten-cards. Ten formulas on ten cards, in the order of the alphabet and with no numbers."""

from _s14 import page
from _s14_12 import tex

from chb.figlib import FULL, figure, tint

H = 3.0
CARDS = ["CH3OH", "CH4", "CO2", "Cu", "H2O", "I2", "N2", "NaCl", "NH3", "SiO2"]
assert CARDS == sorted(CARDS, key=str.lower) and len(set(CARDS)) == 10


@figure("s14-99-ten-cards", size=(FULL, H), kind="map",
        alt="Ten empty cards in two rows, each with one formula at the top: CH3OH, CH4, CO2, Cu, H2O, I2, N2, NaCl, NH3, SiO2. Under each formula stand three words "
            "with a line to write on: kind, shape, lets go. A small square in the corner waits for the place in the order.")
def cards(c):
    page(c, FULL, H)
    w, h = 2.48, 3.5
    for k, formula in enumerate(CARDS):
        x, y = 0.22 + 2.64 * (k % 5), 3.95 - 3.75 * (k // 5)
        c.rounded_rect(x, y, x + w, y + h, 0.12, color="#5A6470", fill=tint("accent", 0.95), width=1.0)
        c.label((x + 0.15, y + h - 0.45), tex(formula), pos="right", size="large", gap=0)
        c.rounded_rect(x + w - 0.55, y + h - 0.68, x + w - 0.13, y + h - 0.24, 0.05, color="#5A6470", fill="white", width=0.8)
        for j, word in enumerate(("kind", "shape", "lets go")):
            v = y + 2.42 - 0.85 * j
            c.text((x + 0.15, v), r"\strut " + word, pos="right", size="footnotesize", gap=0, color="muted")
            c.segment((x + 0.15, v - 0.42), (x + w - 0.15, v - 0.42), color="#9CA3AF", width=0.7)
