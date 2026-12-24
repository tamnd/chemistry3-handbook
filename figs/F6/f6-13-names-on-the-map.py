"""F6, Chapter 13, fig:nmt-map. The seven places of the chapter on a map of the land."""

from _f6_13 import FULL, SLIP, SOURCE, W, bold, box, figure, land, page, say

PLACES = (("Zurich", 8.5, 47.4, "1920", SOURCE), ("Freiburg", 7.8, 48.0, "1926", SOURCE), ("Oxford", -1.3, 51.75, "1940", SOURCE), ("Wilmington", -75.5, 39.7, "1930", SOURCE),
          ("Honolulu", -157.8, 21.3, "1915", SLIP), ("Tokyo", 139.7, 35.7, "1908, 1918", SLIP), ("Calcutta", 88.4, 22.6, "1889, 1896", SLIP))
TAGS = {"Zurich": (6.75, 2.2), "Freiburg": (8.9, 5.95), "Oxford": (5.6, 5.55), "Wilmington": (2.6, 3.15), "Honolulu": (0.1, 2.35), "Tokyo": (11.3, 2.85), "Calcutta": (9.2, 1.85)}


@figure("f6-13-names-on-the-map", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="A map of the land from the Pacific to Japan. Blue dots: Zurich 1920, Freiburg 1926, Oxford 1940, Wilmington 1930. Orange dots: Honolulu 1915, Tokyo 1908 and 1918, Calcutta 1889 and 1896.")
def world(c):
    page(c, FULL, 2.55)
    at, _ = land(c, 0.05, 0.1, W - 0.1, (-175, 165, -25, 72), 1.62)
    for name, lon, lat, years, col in PLACES:
        x, y = at(lon, lat)
        u, v = TAGS[name]
        w = 0.35 + 0.165 * max(len(name) * 1.08, len(years))
        c.segment((x, y), (min(max(x, u), u + w), v + 0.45 if y > v + 0.45 else v - 0.45 if y < v - 0.45 else v), color=col, width=0.9)
        c.circle((x, y), 0.1, n=24, color=col, fill=col, width=0.4)
        box(c, u, v - 0.45, u + w, v + 0.45, col, "white", 0.9)
        say(c, u + w / 2, v + 0.21, [bold(name), years], color=col)
