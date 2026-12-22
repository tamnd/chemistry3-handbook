"""F3, Chapter 4, fig:tru-hidden-coin-sum. Two displays end to end, the display of both, and the coin that is left."""

from _f3_04 import MEAN, READ, tint

from chb.figlib import FULL, figure

APPLE, CUP, COIN = 150.0, 96.3, 7.5
R1, R2, R12 = APPLE + COIN, CUP + COIN, APPLE + CUP + COIN
assert (R1, R2, round(R12, 1), round(R1 + R2 - R12, 1)) == (157.5, 103.8, 253.8, 7.5)
U = 9.7 / (R1 + R2)


@figure("f3-04-hidden-coin-sum", size=(FULL, 1.75), kind="drawing",
        alt="Two rows of bars to one scale. The upper row has the display of the apple, 157.5 grams, and the display of the "
            "cup, 103.8 grams, end to end, and each of them ends with a thin red piece, the coin. The lower row has the "
            "display of both together, 253.8 grams, with the coin only once. The lower row is shorter by one coin.")
def hidden_coin_sum(c):
    def row(y, parts):
        x = 0.0
        for name, m in parts:
            w = m * U
            red = name == "coin"
            c.polygon([(x, y), (x + w, y), (x + w, y + 0.62), (x, y + 0.62)], fill=MEAN if red else tint(READ, 0.7),
                      color=MEAN if red else READ, width=0.7)
            if not red:
                c.text((x + w / 2, y + 0.31), name, pos="center")
            x += w
        return x

    def span(x0, x1, y, words):
        c.segment((x0 + 0.03, y), (x1 - 0.03, y), width=0.6)
        for x in (x0 + 0.03, x1 - 0.03):
            c.segment((x, y - 0.08), (x, y + 0.08), width=0.6)
        c.text(((x0 + x1) / 2, y), words, pos="above", gap=2)

    a = row(1.45, [("apple", APPLE), ("coin", COIN), ("cup", CUP), ("coin", COIN)])
    span(0, R1 * U, 2.27, "first display, 157.5 g")
    span(R1 * U, a, 2.27, "second display, 103.8 g")
    b = row(0.55, [("apple", APPLE), ("cup", CUP), ("coin", COIN)])
    c.text((b / 2, 0.42), "display of both together, 253.8 g", pos="below", gap=2)
    c.polygon([(b, 0.55), (a, 0.55), (a, 1.17), (b, 1.17)], color=MEAN, width=0.9, dash="dashed")
    c.arrow(((a + b) / 2, 0.16), ((a + b) / 2, 0.5), color=MEAN, width=0.9)
    c.text(((a + b) / 2 + 0.15, 0.02), "missing: 7.5 g", pos="left", gap=0, color=MEAN)
