"""T4, Chapter 5: the four places of the section on a map"""

from _t4_05 import BACK, data, dot, figure, FILL, FULL, GREY, page, says, SKY, tint, words, WRONG

H = 3.2


@figure("t4-05-four-towns", size=(FULL, H), kind="map", aspect="auto",
        alt="A map of the Atlantic with America, Europe and Africa and four dots: West in 2013 with 14 or 15 dead, Texas City in 1947 with 567 to 581, Oppau in 1921 with more than 560, and Beirut in 2020 with 218 to 220.")
def f(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 0.2, 13.4, 0.8, 7.7
    west, east, south = -112.0, 50.0, 0.0
    s = (x1 - x0) / (east - west)
    north = south + (y1 - y0) / (1.25 * s)

    def at(lon, lat):
        return x0 + s * (lon - west), y0 + 1.25 * s * (lat - south)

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

    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(SKY, 0.88), color=None, layer=BACK)
    rings = {}
    for r in data("F4", "land-outline", "extract", "land.csv"):
        rings.setdefault(r["ring"], []).append((float(r["lon"]), float(r["lat"])))
    for ring in rings.values():
        for k, limit, sign in ((0, east, 1), (0, west, -1), (1, north, 1), (1, south, -1)):
            ring = cut(ring, k, limit, sign) if ring else ring
        if len(ring) > 2:
            c.polygon([at(*p) for p in ring], fill="#F3EFE6", color=GREY, width=0.5, layer=FILL)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=None, color=GREY, width=0.8)
    for lon, lat, lines, x, y in ((-97.09, 31.80, ["West, 2013", "14 or 15 dead"], 2.3, 5.3), (-94.90, 29.38, ["Texas City, 1947", "567 to 581 dead"], 4.6, 3.0), (8.43, 49.52, ["Oppau, 1921", "more than 560 dead"], 6.7, 5.3), (35.52, 33.90, ["Beirut, 2020", "218 to 220 dead"], 10.6, 2.4)):
        p = at(lon, lat)
        c.segment({2.3: (1.9, 4.75), 4.6: (3.4, 3.35), 6.7: (8.1, 5.5), 10.6: (11.0, 3.0)}[x], p, color=WRONG, width=0.9)
        dot(c, *p, "measured", WRONG, 3.6)
        words(c, x, y, lines)
    says(c, 13.4, 0.4, "drawn after Natural Earth")
