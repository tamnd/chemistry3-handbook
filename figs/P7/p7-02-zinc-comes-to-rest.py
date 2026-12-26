"""P7, Chapter 2, fig:sit-zinc-comes-to-rest. Ions leave a zinc strip until as many come back as leave."""

from _p7 import CATION, STRUT, WATER, ZINC, electron, page, tint

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"
PANELS = (("more leave", 4, 1, 0), ("leaving gets harder", 3, 2, 2), ("as many come back", 2, 2, 4))    # words, out, in, ions in the water


@figure("p7-02-zinc-comes-to-rest", size=(FULL, 2.5), kind="particles",
        alt="Three panels with zinc at the left and water at the right. First: four arrows out of the metal and one back, and no charge. "
            "Second: three arrows out and two back, two zinc ions in the water and four electrons in the metal. Third: two arrows out "
            "and two back, four zinc ions in the water and eight electrons in the metal.")
def rest(c):
    page(c, FULL, 2.5)
    y0, y1 = 1.05, 5.75
    for n, (words, out, back, ions) in enumerate(PANELS):
        x0 = 0.15 + 4.5 * n
        xb, x1 = x0 + 1.35, x0 + 4.15
        c.path([(x0, y0), (xb, y0), (xb, y1), (x0, y1)], closed=True, width=0.6, fill=tint(ZINC, 0.45), layer=BACK)
        c.path([(xb, y0), (x1, y0), (x1, y1), (xb, y1)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
        rows = [y1 - 0.55 - 0.9 * k for k in range(5)]
        ways = {4: "ooboo", 3: "obobo", 2: "obob"}[out]
        assert ways.count("o") == out and ways.count("b") == back
        for y, way in zip(rows, ways, strict=False):
            p, q = (xb - 0.35, y), (xb + 0.95, y)
            c.arrow(*((p, q) if way == "o" else (q, p)), width=1.3, color="ink" if way == "o" else "accent",
                    dash="solid" if way == "o" else "densely dashed")
        for k in range(2 * ions):
            electron(c, x0 + 0.3 + 0.42 * (k % 2), y0 + 0.35 + 1.05 * (k // 2) + 0.0, 0.13)
        for k in range(ions):
            p = (xb + 1.75, y0 + 0.55 + 1.05 * k)
            c.circle(p, 0.34, color=CATION, width=0.9, fill=tint(CATION, 0.85), layer=MARK)
            c.label(p, "2+", pos="center", color=CATION)
        c.text(((x0 + x1) / 2, 0.65), STRUT + words)
        if n == 0:
            c.text((x0 + 0.5, y0 + 0.35), STRUT + "zinc")
            c.text((x1 - 0.1, y0 + 0.35), STRUT + "water", pos="left", gap=0)
