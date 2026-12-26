"""F6, front matter, fig:f6-map-world. The places of the volume outside Europe, and five roads of ore, dye, metal and saltpetre.

The lines join the beginning and the end that a chapter names. They are not the ways of the ships."""

from _f6_00_map import FULL, SLIP, SOURCE, TODAY, W, canvas, figure, land, marks, road

PLACES = [(1, 120.0, 29.0), (2, 109.0, 34.4), (3, 113.6, 34.7), (4, 32.5, 16.1), (5, 35.0, 29.8), (6, 43.3, 35.5), (7, 73.7, 24.4), (8, 77.5, 11.1), (9, 78.4, 17.4),
          (10, 13.0, -4.0), (11, 29.9, 31.2), (12, 44.4, 33.3), (13, -76.7, 5.7), (14, -69.7, -20.5), (15, 88.4, 22.6), (16, -73.0, -1.5), (17, 5.6, 6.3),
          (18, -71.1, 42.4), (19, -75.5, 39.7), (20, -157.8, 21.3), (21, 139.7, 35.7), (22, 140.9, 38.3)]
WISH = {1: (0.35, -0.1), 2: (-0.35, 0.1), 3: (0.1, 0.35), 5: (0.0, -0.3), 11: (-0.35, -0.1), 6: (0.1, 0.4), 12: (0.4, -0.05), 13: (-0.3, 0.1), 16: (-0.2, -0.2), 18: (0.25, 0.2),
        19: (0.4, -0.3), 21: (0.1, -0.35), 22: (0.1, 0.3), 9: (0.25, 0.15), 8: (0.2, -0.3), 7: (0.05, 0.45), 15: (0.35, 0.0)}


@figure("f6-00-map-world", size=(FULL, 2.75), aspect="auto", kind="map",
        alt="A map of the land with the numbers 1 to 22 at places in Asia, Africa and America. Five arrows: saltpetre from the desert of Chile to Europe, indigo from Calcutta to London, "
            "steel from Golconda to Persia, brass rings from the west of Germany to West Africa, and lead of a mineral from North Carolina to Harvard.")
def world(c):
    canvas(c, FULL, 2.75)
    x, y, w = 0.05, 0.08, W - 0.1
    at, h = land(c, x, y, w, (-168, 152, -36, 68), 1.55)
    london, chile, calcutta, golconda = at(0, 51.5), at(-69.7, -20.5), at(88.4, 22.6), at(78.4, 17.4)
    road(c, [chile, at(-30, 12), at(-9, 46)], TODAY, "saltpetre", at(-34, -3), "right")
    road(c, [calcutta, at(66, 46), at(30, 56), (london[0] + 0.1, london[1])], SOURCE, "indigo", at(66, 54), "center")
    road(c, [golconda, at(58, 30)], SLIP, "steel", at(61, 14), "center")
    road(c, [at(7.5, 50.5), at(6.0, 10.5)], SLIP, "brass", at(4, 25), "left")
    road(c, [at(-82, 35.5), at(-80, 41.8), at(-72.4, 42.4)], SLIP, "lead", at(-88, 33.5), "left")
    marks(c, at, PLACES, (x, y, x + w, y + h), WISH)
