"""T4, Chapter 8: three places with a heap"""

from _t4_08 import BACK, data, dot, FILL, GREY, GYPSUM_INK, page, SALT_INK, says, tint, words, WRONG

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-08-map-of-three-heaps", size=(FULL, H), aspect="auto", kind="map",
        alt="A map of the Atlantic with the coasts of America, Europe and Africa. Three filled dots: Piney Point in Florida, Kėdainiai in Lithuania, Sfax in Tunisia, each with the years and what is there.")
def f(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 0.2, 13.2, 0.8, 7.2
    west, east, south, north = -100.0, 45.0, 5.0, 0.0
    s = (x1 - x0) / (east - west)
    north = south + (y1 - y0) / (1.25 * s)
    at = lambda lon, lat: (x0 + s * (lon - west), y0 + 1.25 * s * (lat - south))
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(SALT_INK, 0.9), color=None, layer=BACK)


    def cut(ring, k, limit, sign):
        out = []
        for p, q in zip(ring, ring[1:] + ring[:1]):
            a, b = sign * (limit - p[k]), sign * (limit - q[k])
            if a >= 0:
                out.append(p)
            if a * b < 0:
                t = a / (a - b)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        return out


    rings = {}
    for r in data("F4", "land-outline", "extract", "land.csv"):
        rings.setdefault(r["ring"], []).append((float(r["lon"]), float(r["lat"])))
    for ring in rings.values():
        for k, limit, sign in ((0, east, 1), (0, west, -1), (1, north, 1), (1, south, -1)):
            ring = cut(ring, k, limit, sign) if ring else ring
        if len(ring) > 2:
            c.polygon([at(*p) for p in ring], fill="#F3EFE6", color=GREY, width=0.5, layer=FILL)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=None, color=GREY, width=0.8)
    for lon, lat, name, text, x, y, side in ((-82.525, 27.629, "Piney Point, Florida", "works from 1966 to 1999", 2.0, 2.75, "right"), (24.029, 55.246, "Kėdainiai, Lithuania", "acid since 1968", 7.6, 6.3, "left"), (10.76, 34.74, "Sfax, Tunisia", "gypsum at the shore", 7.3, 4.1, "left")):
        p = at(lon, lat)
        if side == "left":
            c.segment((x + 0.1, y), p, color=WRONG, width=0.9)
        dot(c, *p, "measured", WRONG, 3.6)
        words(c, x, y, [name, text], pos=side)
    says(c, 13.3, 0.4, "drawn after Natural Earth")
