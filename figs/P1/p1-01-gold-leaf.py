"""P1, Chapter 1, fig:ato-gold-leaf. The layers of a leaf of gold, from the weight that Faraday gives."""

from _p1_01 import DENSITY, GOLD, MARK, edge

from chb.figlib import FULL, figure, tint

GRAMS, AREA = 384 * 0.06479891, 2000 * (3.375 * 2.54) ** 2         # 384 grains, and 2000 squares of 3 3/8 inches, in cm2
THICK = GRAMS / DENSITY["Au"] / AREA * 1e7                         # nm
LAYERS = THICK * 1000 / edge("Au")
assert round(THICK) == 88 and round(LAYERS, -1) == 340
assert f"{GRAMS:.1f} {AREA / 1e4:.1f}" == "24.9 14.7"

@figure("p1-01-gold-leaf", size=(FULL, 3.2), kind="crystal",
        alt="Left, a leaf of gold from the side, 88 nanometres thick, drawn as 34 stripes. Right, one stripe enlarged: "
            "ten rows of small squares with one atom of gold in each, 2.6 nanometres high together.")
def gold_leaf(c):
    h, w, n = 6.8, 3.6, 34
    s = h / n
    for k in range(n):
        c.path([(1.4, k * s), (1.4 + w, k * s), (1.4 + w, (k + 1) * s), (1.4, (k + 1) * s)], closed=True,
               fill=tint(GOLD, 0.25 if k % 2 else 0.55), color=None)
    c.path([(1.4, 0), (1.4 + w, 0), (1.4 + w, h), (1.4, h)], closed=True, width=0.8)
    c.segment((1.15, 0), (1.15, h), width=0.8)
    for y in (0, h):
        c.segment((1.03, y), (1.27, y), width=0.8)
    c.text((0.95, h / 2), "88 nm", pos="left")
    c.text((1.4 + w / 2, -0.4), "34 stripes")
    a, x0, y0 = 0.5, 7.2, 0.9
    for i in range(10):
        for j in range(10):
            x, y = x0 + a * i, y0 + a * j
            c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color="muted", width=0.4)
            c.circle((x + a / 2, y + a / 2), a / 2 - 0.015, fill=tint(GOLD, 0.35), color=None)
    k = 17
    c.segment((1.4 + w, k * s), (x0, y0), color=MARK, width=0.7)
    c.segment((1.4 + w, (k + 1) * s), (x0, y0 + 10 * a), color=MARK, width=0.7)
    c.segment((x0 + 10 * a + 0.2, y0), (x0 + 10 * a + 0.2, y0 + 10 * a), width=0.8)
    for y in (y0, y0 + 10 * a):
        c.segment((x0 + 10 * a + 0.08, y), (x0 + 10 * a + 0.32, y), width=0.8)
    c.text((x0 + 10 * a + 0.3, y0 + 5 * a), f"{edge('Au') / 100:.1f} nm", pos="right")
    c.text((x0 + 5 * a, y0 - 0.4), "one stripe is ten rooms high")
