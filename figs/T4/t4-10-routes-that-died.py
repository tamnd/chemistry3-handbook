"""T4, Chapter 10, fig:ole-routes-that-died. Ways to six products since 1914: the bars of the old ways and of the ways that took their place."""

from _t4_10 import FULL, GOOD, GREY, WRONG, figure, page, says, tint, words

H = 3.6
# product, (old way, soft start or None, first full year, last full year, year where it has faded), the same for the new way
ROWS = [("ethylene oxide", ("chlorine", None, 1914, 1950, 1975), ("silver", None, 1937, 2026, None)),
        ("ethanol", ("sulfuric acid", None, 1930, 1950, 1980), ("water directly", None, 1947, 1995, 2020)),
        ("ethanal", ("acetylene, mercury", None, 1932, 1968, None), ("palladium", None, 1960, 1980, 2026)),
        ("butanal", ("cobalt", None, 1938, 1970, 1980), ("rhodium", 1970, 1980, 2026, None)),
        ("vinyl acetate", ("acetylene", 1920, 1935, 1965, 1985), ("ethene, palladium", 1960, 1980, 2026, None)),
        ("vinyl chloride", ("acetylene, mercury", 1920, 1935, 1960, 1985), ("ethene, chlorine", 1945, 1965, 2026, None))]


@figure("t4-10-routes-that-died", size=(FULL, H), aspect="auto", kind="graph",
        alt="A time line from 1910 to today with six products, each with an old way and a newer one. Ethylene oxide over chlorine from 1914, over silver from 1937. "
            "Ethanol with sulfuric acid from 1930, directly from 1947. Ethanal with mercury from 1932 to 1968, with palladium from 1960. Butanal with cobalt from "
            "1938, with rhodium since the 1970s. Vinyl acetate and vinyl chloride first from acetylene, then from ethene, with soft ends.")
def views(c):
    page(c, FULL, H)
    t = lambda year: 3.1 + (year - 1910) / 120 * 10.2                                        # noqa: E731
    for year in (1920, 1940, 1960, 1980, 2000, 2020):
        c.segment((t(year), 1.2), (t(year), 8.85), color="#D4D4D8", width=0.6, layer=1)
        words(c, t(year), 0.9, str(year))
    for k, (name, old, new) in enumerate(ROWS):
        y = 8.2 - 1.24 * k
        words(c, 0.2, y - 0.2, name, pos="right")
        for (way, soft, a, b, faded), ink, yy in ((old, WRONG, y), (new, GOOD, y - 0.48)):
            box = lambda p, q, shade, top=yy: c.polygon([(t(p), top - 0.2), (t(q), top - 0.2), (t(q), top + 0.2), (t(p), top + 0.2)], fill=tint(ink, shade), color=tint(ink, shade), width=0.3)     # noqa: E731, B023
            for lo, hi, up in ((soft, a, True), (b, faded, False)):
                if lo is not None and hi is not None:
                    for i in range(12):
                        s = (i + 0.5) / 12
                        box(lo + (hi - lo) * i / 12, lo + (hi - lo) * (i + 1) / 12, 0.55 + 0.43 * (1 - s if up else s))
            box(a, b, 0.55)
            words(c, t(a) + 0.12, yy, way, pos="right")
    for k, what in ((3, "still for longer chains"), (4, "still about one third"), (5, "still the main way in China")):
        words(c, t(1987), 8.2 - 1.24 * k, what, pos="right", colour=WRONG)
    for i, (ink, what) in enumerate(((WRONG, "the old way"), (GOOD, "the way that took its place"))):
        x = 0.3 + 2.6 * i
        c.polygon([(x, 0.2), (x + 0.4, 0.2), (x + 0.4, 0.5), (x, 0.5)], fill=tint(ink, 0.55), color=tint(ink, 0.55), width=0.3)
        words(c, x + 0.5, 0.35, what, pos="right")
    says(c, 13.2, 0.35, "claimed: a soft end has no exact year")
    assert GREY
