"""E2, Chapter 7: the Mississippi and the Amazon as columns of charge on one scale, and the Amazon eight times as high."""

from _e2_07 import AMAZON, BACK, FINE, FULL, MISSISSIPPI, figure, page, pair, sides, words

H = 3.05
PER = 1.42                                # centimetres for a millimole of charge


@figure("e2-07-bars-of-charge", size=(FULL, H), kind="drawing",
        alt="Three pairs of columns. The Mississippi has 3.66 millimoles of charge on each side: calcium, magnesium, sodium and a little potassium on the left, hydrogencarbonate, sulfate and chloride on the right. The Amazon on the same scale is a low pair of 0.4. Beside it the same pair is drawn eight times as high: calcium, magnesium and sodium, and hydrogencarbonate, sulfate and chloride. Its left column is a little lower than the right one.")
def draw(c):
    page(c, FULL, H)
    for k in range(5):
        y = 1.0 + PER * k
        c.segment((1.0, y), (13.3, y), color="light", width=0.6, layer=BACK)
        words(c, 0.85, y, str(k), pos="left", size=FINE)
    words(c, 0.1, 7.2, "mmol of charge in a litre", pos="right")
    pair(c, 3.4, 1.0, 1.3, *sides(MISSISSIPPI), PER)
    plus, minus = sides(AMAZON)
    pair(c, 7.05, 1.0, 1.0, plus, minus, PER, names=False)
    pair(c, 11.0, 1.0, 1.3, plus, minus, 8 * PER)
    words(c, 3.4, 0.2, "Mississippi")
    words(c, 7.05, 0.2, "Amazon")
    words(c, 11.0, 0.2, "Amazon, eight times as high")
    c.segment((8.2, 1.35), (8.85, 1.9), color="muted", width=0.7, dash="dashed")
    c.segment((8.2, 1.6), (8.85, 4.9), color="muted", width=0.7, dash="dashed")
