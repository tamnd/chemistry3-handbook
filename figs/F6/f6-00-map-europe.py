"""F6, front matter, fig:f6-map-europe. The places of the volume in Europe, and the road of the ore from Joachimsthal to Paris."""

from _f6_00_map import FULL, SLIP, TODAY, W, canvas, figure, land, marks, road

PLACES = [(1, 21.4, 44.3), (2, 12.5, 41.9), (3, 12.7, 55.9), (4, 4.35, 50.85), (5, -1.3, 51.75), (6, 0.5, 44.85), (7, 2.35, 48.85), (8, 17.6, 59.9), (9, -0.1, 51.5),
          (10, -2.2, 53.5), (11, 7.7, 45.1), (12, 18.1, 59.3), (13, 8.9, 44.4), (14, 8.4, 49.0), (15, 16.4, 48.2), (16, 30.3, 59.9), (17, 13.3, 50.9), (18, 13.4, 52.5),
          (19, 8.4, 49.5), (20, 12.9, 50.4), (21, 2.9, 50.85), (22, 4.3, 52.1), (23, 6.1, 46.2), (24, 8.5, 47.4)]
WISH = {5: (-0.45, 0.0), 9: (-0.1, -0.35), 21: (-0.25, 0.1), 4: (0.35, -0.15), 22: (0.1, 0.3), 14: (-0.35, -0.15), 19: (0.0, 0.35), 17: (0.35, 0.2), 20: (0.3, -0.25), 12: (0.35, -0.1),
        8: (-0.1, 0.3), 11: (-0.35, 0.0), 13: (0.25, -0.3), 23: (-0.4, 0.1), 24: (0.4, 0.05), 7: (-0.3, -0.1)}


@figure("f6-00-map-europe", size=(FULL, 3.35), aspect="auto", kind="map",
        alt="A map of Europe from Ireland to Russia with the numbers 1 to 24 at the places of the volume. Most of them stand between London, Paris and Berlin. One arrow goes from "
            "Joachimsthal to Paris, with the word ore. A second one comes from the Atlantic Ocean, with the word saltpetre.")
def europe(c):
    canvas(c, FULL, 3.35)
    x, y, w = 0.05, 0.08, W - 0.1
    at, h = land(c, x, y, w, (-12, 34, 40, 61.5), 1.31)
    road(c, [at(12.9, 50.4), at(3.0, 48.95)], SLIP, "ore", at(10.2, 50.75), "center")
    road(c, [at(-11.5, 45.5), at(-5.4, 48.9)], TODAY, "saltpetre", at(-10.8, 45.2), "right")
    marks(c, at, PLACES, (x, y, x + w, y + h), WISH)
