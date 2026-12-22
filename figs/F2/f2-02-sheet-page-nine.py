"""F2, Chapter 2, fig:lbl-sheet-page-nine. A part of Section 9 for acetone. Values: PubChem 180, card of ILO and WHO; limits: NFPA."""

from _f2_label import MARK, left, tint

from chb.figlib import FULL, figure

ROWS = [("state, colour", "liquid, colourless", 0), ("odour", "characteristic", 0), ("melting point", "\u221295 °C", 0), ("boiling point", "56 °C", 1),
        ("lower and upper limit for burning in air", r"2.5 \% and 12.8 \% (volume)", 1), ("flash point", "\u221218 °C, closed cup", 1),
        ("temperature at which it lights without a flame", "465 °C", 0), ("vapour pressure at 20 °C", "24 kPa", 0),
        ("density of the vapour, air = 1", "2.0", 0), ("density of the liquid, water = 1", "0.8", 0), ("mixes with water", "in all amounts", 0)]


@figure("f2-02-sheet-page-nine", size=(FULL, 2.65), kind="drawing",
        alt="A part of page 6: Section 9, physical and chemical properties. " + "; ".join(f"{a}: {b}" for a, b, _ in ROWS).replace("\\", "")
            + ". The lines for the boiling point, the limits and the flash point are marked.")
def page_nine(c):
    c.view(0, 13.4, 0, 6.7)
    c.path([(0.4, 0.05), (0.4, 6.6), (13.0, 6.6), (13.0, 0.05)], fill="white", width=1.0)
    left(c, 0.9, 6.15, "9. Physical and chemical properties", size="normalsize")
    left(c, 10.65, 6.15, "page 6 of 11", size="footnotesize")
    c.segment((0.9, 5.75), (12.5, 5.75), width=0.6)
    for i, (a, b, on) in enumerate(ROWS):
        y = 5.4 - 0.49 * i
        if on:
            c.path([(0.7, y - 0.23), (12.7, y - 0.23), (12.7, y + 0.23), (0.7, y + 0.23)], closed=True, fill=tint(MARK, 0.82), color=None)
        left(c, 0.9, y, a)
        left(c, 8.4, y, b)
