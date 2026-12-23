"""Q1, Chapter 6, fig:spi-three-views-lithium. The metal under oil, the atom with its two clouds, and the three measured prices."""

from _q1_06 import BACK, FILL, FULL, GREY, INK, KINETIC, SQUARE, bar, math, nucleus, page, prices, text, tint

from chb.figlib import figure

COLOURS = "real"
H = 2.75
LI = prices()["Li"]
assert [round(v, 2) for v in LI] == [5.39, 75.64, 122.45]


@figure("q1-06-three-views-lithium", size=(FULL, H), kind="three-views",
        alt="Three pictures side by side. A silvery grey piece of metal swims on oil in a jar. An atom with a small dark cloud for two electrons and a wide pale cloud for one. "
            "Three bars for the prices of the electrons: 5.39, 75.64 and 122.45 electronvolts.")
def views(c):
    page(c, FULL, H)
    # the metal under its oil
    x, y = 2.1, 1.0
    c.path([(x - 1.35, y + 0.08), (x + 1.35, y + 0.08), (x + 1.35, y + 2.6), (x - 1.35, y + 2.6)], closed=True, color=None, fill="#F3E9C6", layer=BACK)
    c.path([(x - 1.4, y + 3.5), (x - 1.4, y), (x + 1.4, y), (x + 1.4, y + 3.5)], color=GREY, width=1.3)
    c.rounded_rect(x - 1.6, y + 3.5, x + 1.6, y + 4.1, 0.1, color=GREY, fill=tint(GREY, 0.6), width=1.0)
    lump = [(-0.8, 2.1), (-0.65, 2.75), (-0.1, 2.95), (0.6, 2.8), (0.85, 2.3), (0.5, 1.95), (-0.3, 1.85)]
    c.path([(x + a, y + b) for a, b in lump], closed=True, color="#6B7280", fill="#B8BCC4", width=1.0)
    c.path([(x - 0.5, y + 2.6), (x + 0.1, y + 2.72), (x + 0.5, y + 2.55), (x - 0.1, y + 2.42)], closed=True, color=None, fill="#E8EAEE")
    text(c, x, y + 1.0, "oil", INK)
    text(c, x, 0.55, "the metal", INK, size="small")
    # the atom
    x, y = 6.5, 3.35
    for i in range(12):
        r = 2.15 * (1 - i / 12)
        c.circle((x, y), r, n=90, color=None, fill=tint(SQUARE, 0.94 - 0.022 * i), layer=BACK)
    for i in range(6):
        c.circle((x, y), 0.55 * (1 - i / 6), n=60, color=None, fill=tint(SQUARE, 0.55 - 0.08 * i), layer=FILL)
    nucleus(c, x, y, 0.1, words="")
    c.segment((x + 0.3, y + 0.32), (x + 0.75, y + 1.62), color=INK, width=0.6)
    text(c, x + 0.75, y + 1.62, "two electrons", INK, "above", gap=1)
    text(c, x, y - 1.55, "one electron", INK)
    text(c, x, 0.55, "the atom", INK, size="small")
    # the prices
    x0, y0, k = 9.9, 1.35, 3.9 / 122.45
    for i, v in enumerate(LI):
        bar(c, x0 + 1.15 * i, y0, 0.7, k * v, KINETIC, 0.35)
        text(c, x0 + 1.15 * i, y0 + k * v, f"{v:.2f}", INK, "above", gap=2)
        text(c, x0 + 1.15 * i, y0, ("first", "second", "third")[i], INK, "below", gap=3)
    c.segment((x0 - 0.6, y0), (x0 + 2.9, y0), color=INK, width=0.8)
    text(c, x0 - 0.6, y0 + 4.75, "eV", INK, "right", gap=0)
    text(c, x0 + 1.15, 0.55, "the prices", INK, size="small")
    assert math.isclose(k * 122.45, 3.9)
