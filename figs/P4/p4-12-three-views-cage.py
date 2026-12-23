"""P4, Chapter 12, fig:cro-three-views. A glass of water, a pair of partners in one cage, and the constant of the way."""

from _p4_12 import FULL, KD, UNDER, WATER, WAY, crowd, lines, page, partner, tint, water

from chb.figlib import figure

R = 0.29


@figure("p4-12-three-views-cage", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left, a glass of water at rest. Middle, a box full of grey water molecules with a blue partner A and a rose "
            "partner B side by side among them. Right, A plus B goes to a pair with a rate constant k with the index D, and below it the formula "
            "8 R T over 3 eta, with the value 7.4 times ten to the ninth litres per mole and second in water.")
def views(c):
    page(c, FULL, 2.4)
    for x, words in ((1.9, "what you see"), (6.65, "what the particles do"), (11.4, "what the symbols say")):
        c.text((x, 5.75), words, color="muted")
    for x in (3.95, 9.3):
        c.segment((x, 0.3), (x, 5.95), color="light", width=0.6)
    # the glass
    at = lambda h: 0.95 + 0.3 * h / 3.9  # noqa: E731
    c.polygon([(1.9 - at(0), 0.8), (1.9 + at(0), 0.8), (1.9 + at(3.0), 3.8), (1.9 - at(3.0), 3.8)], color=None, fill=tint("#0EA5E9", 0.84), layer=UNDER)
    c.segment((1.9 - at(3.0), 3.8), (1.9 + at(3.0), 3.8), color=WATER, width=1.1)
    c.path([(1.9 - at(3.9), 4.7), (1.9 - at(0), 0.8), (1.9 + at(0), 0.8), (1.9 + at(3.9), 4.7)], width=1.5)
    # the pair in its cage
    a, b = (6.34, 2.95), (6.95, 3.08)
    x0, y0, x1, y1 = 4.3, 0.6, 9.0, 5.25
    for p in crowd((x0, y0, x1, y1), R, fixed=[(*a, 0.32), (*b, 0.32)], seed=5, spread=1.03, shake=0.5):
        water(c, *p, R)
    partner(c, *a, "A", 0.31)
    partner(c, *b, "B", 0.31)
    c.rounded_rect(x0 - 0.05, y0 - 0.05, x1 + 0.05, y1 + 0.05, 0.12, color="muted", width=0.7)
    # the symbols
    c.label((11.4, 4.75), r"\mathrm{A + B} \xrightarrow{\;k_\mathrm{D}\;} \mathrm{A\,B}", pos="center", color=WAY)
    c.label((11.4, 3.25), r"k_\mathrm{D} = \dfrac{8\,R\,T}{3\,\eta}", pos="center", size="large")
    lines(c, 11.4, 1.85, "in water at 25 °C", color="muted", size="footnotesize")
    assert round(KD / 1e9, 1) == 7.4
    c.label((11.4, 1.35), r"7.4 \times 10^{9}", pos="center")
    c.label((11.4, 0.85), r"\mathrm{L\,mol^{-1}\,s^{-1}}", pos="center", size="footnotesize")
