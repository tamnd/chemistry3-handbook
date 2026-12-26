"""T2, Chapter 3, fig:cdc-one-temperature-or-many. A steel plate of 1 mm and a wooden block of 10 cm while they cool in the same air."""

from _t2_03 import BACK, FULL, HEAT, LAM, STEEL, WATER, WOOD, figure, flux, graph, math, page, rect, says, ten, words


def modes(b):
    """The first ten roots of z tan z = b, by halving."""
    out = []
    for n in range(10):
        lo, hi = n * math.pi + 1e-9, (n + 0.5) * math.pi - 1e-9
        for _ in range(70):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m * math.tan(m) < b else (lo, m)
        out.append(lo)
    return out


def inside(x, fo, b):
    """The share of the start that is left at x (from 0 in the middle to 1 at the surface) at the time fo = a t / L^2."""
    return sum(4 * math.sin(z) / (2 * z + math.sin(2 * z)) * math.exp(-z * z * fo) * math.cos(z * x) for z in modes(b))


@figure("t2-03-one-temperature-or-many", size=(FULL, 3.0), kind="graph",
        alt="Two cuts through a thing that cools in air. The steel plate of 1 millimetre has a level line inside at each time. The wooden block of 10 centimetres has "
            "round hills that are warm in the middle and colder at the surface.")
def views(c):
    page(c, FULL, 3.0)
    y0, y1 = 1.3, 6.2
    up = lambda s: y0 + 4.5 * s                                     # noqa: E731
    steel, wood = 10 * 0.0005 / LAM["stainless steel"], 10 * 0.05 / LAM["wood"]
    assert steel < 0.001 and round(wood, 1) == 3.3
    for x, w, b, ink, name, size, falls_ in ((1.8, 1.2, steel, STEEL, "steel, 1 mm", 0, (1.0, 0.7, 0.4)), (6.4, 4.6, wood, WOOD, "wood, 10 cm", 1, (0.02, 0.15, 0.5))):
        rect(c, x, y0, x + w, y1, colour=ink, fill=ink, k=0.75, width=1.1, layer=BACK)
        for s, k, dash in zip(falls_, (2.1, 1.7, 1.4), ("solid", "dashed", "dotted"), strict=True):
            at = (lambda u, s=s: s * 0.95) if not size else (lambda u, s=s: 0.95 * inside(abs(u), s, b))
            pts = [(x + w / 2 * (1 + u / 40), up(at(u / 40))) for u in range(-40, 41)]
            c.path(pts, color=HEAT, width=k, dash=dash)
        for side in (1, -1):
            a = x + w if side == 1 else x
            flux(c, (a + side * 0.1, y0 + 0.7), (a + side * 1.0, y0 + 0.7), "heat")
        words(c, x + w / 2, 6.6, name)
        words(c, x + w / 2, 0.85, "one temperature" if not size else "many temperatures")
    words(c, 0.75, up(0.62), "air", colour=WATER)
    words(c, 4.0, up(0.62), "air", colour=WATER)
    words(c, 5.5, up(0.62), "air", colour=WATER)
    words(c, 12.1, up(0.62), "air", colour=WATER)
    for k, (name, w, dash) in enumerate((("first", 2.1, "solid"), ("then", 1.7, "dashed"), ("later", 1.4, "dotted"))):
        c.segment((1.2 + 2.3 * k, 0.3), (1.9 + 2.3 * k, 0.3), color=HEAT, width=w, dash=dash)
        words(c, 2.0 + 2.3 * k, 0.3, name, pos="right")
    says(c, 13.2, 0.3, "computed")
