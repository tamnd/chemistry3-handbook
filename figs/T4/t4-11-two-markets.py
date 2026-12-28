"""T4, Chapter 11, fig:btx-two-markets. What one tonne of cumene brings when propanone sells, sells badly, or is burned. Invented prices."""

from _t4_11 import CUM, ENERGY, PHE, PRO, RIGHT, RING, ROUND, WRONG, arrow, figure, page, tint, tonne, words

H, W = 3.2, 4.92
A, B, COST = PHE / CUM, PRO / CUM, 95                                  # tonnes from one tonne of cumene, and the invented cost
PRICE, SECOND = 100, (60, 20, 10)
SUMS = [A * PRICE + B * p for p in SECOND]
assert [round(v) for v in SUMS] == [107, 88, 83]


@figure("t4-11-two-markets", size=(W, H), kind="graph", aspect="auto",
        alt="Three bars. In each the phenol part is 78. The propanone part is 29, then 10, then 5, so that the sums are 107, 88 and 83. A dashed line at 95 marks the cost. Only the first bar reaches over it.")
def draw(c):
    page(c, W, H)
    y0, k = 1.75, 0.043
    c.path([(1.3, y0), (1.3, 6.75)], arrow="->", width=1.0)
    c.segment((1.3, y0), (11.9, y0), width=1.0)
    words(c, 1.0, 7.3, "value of the products of one tonne of cumene", pos="right", colour="mutedtext")
    for v in (0, 25, 50, 75, 100):
        c.segment((1.22, y0 + k * v), (1.3, y0 + k * v), width=0.8)
        words(c, 1.15, y0 + k * v, str(v), pos="left", gap=0)
    for x, p, s, name in zip((2.7, 5.6, 8.5), SECOND, SUMS, (["year 1:", "propanone sells"], ["year 2:", "its market is full"], ["year 3:", "it is burned"]), strict=True):
        a = k * A * PRICE
        c.polygon([(x - 0.75, y0), (x + 0.75, y0), (x + 0.75, y0 + a), (x - 0.75, y0 + a)], fill=tint(RING, 0.55), color=RING, width=0.9)
        c.polygon([(x - 0.75, y0 + a), (x + 0.75, y0 + a), (x + 0.75, y0 + k * s), (x - 0.75, y0 + k * s)], fill=tint(ROUND, 0.5), color=ROUND, width=0.9)
        words(c, x, y0 + a / 2, ["phenol", "78"])
        words(c, x, y0 + k * max(s, COST) + 0.32, str(round(s)), colour=RIGHT if s > COST else WRONG)
        words(c, x, 0.9, name)
    c.segment((1.3, y0 + k * COST), (10.1, y0 + k * COST), color=ENERGY, width=1.3, dash="dashed")
    words(c, 10.2, y0 + k * COST, "cost 95", pos="right", colour=ENERGY)
    c.segment((9.3, y0 + k * (A * 100 + 2.4)), (10.1, y0 + k * 72), color=ROUND, width=0.8)
    words(c, 10.2, y0 + k * 70, "propanone", pos="right", colour=ROUND)
