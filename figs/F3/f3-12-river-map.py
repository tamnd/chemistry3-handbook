"""F3, Chapter 12, fig:awt-river-map. The mean delta of hydrogen at the 391 places of data/F3/usgs-rivers-2000, on a map without
borders. Alaska, Hawaii and Puerto Rico stand in boxes, each with its own scale."""

from _f3_12 import weight
from _f3_12_rivers import CLASSES, MEANS, STATIONS, colour_of

from chb.figlib import FULL, figure

COLOURS = "real"
BOXES = {"AK": ("Alaska", (165, 129, 54, 72), (0.0, 0.1, 2.7, 1.95)), "HI": ("Hawaii", (160, 154.5, 18.7, 22.6), (3.3, 0.1, 1.7, 1.45)),
         "PR": ("Puerto Rico", (67.6, 65.6, 17.7, 18.7), (12.6, 0.1, 1.9, 1.2))}
X, Y = 0.205, 0.205 / 0.78        # cm for a degree of longitude and of latitude, at 38 degrees north


def place(r):
    lon, lat = float(r["longitude"]), float(r["latitude"])
    if r["state"] in BOXES:
        _, (a, b, p, q), (x, y, w, h) = BOXES[r["state"]]
        return x + w * (a - lon) / (a - b), y + h * (lat - p) / (q - p)
    return 0.6 + X * (125 - lon), 0.5 + Y * (lat - 25)


@figure("f3-12-river-map", size=(FULL, 3.4), kind="map",
        alt="A map of 391 places on rivers of the United States, coloured by the hydrogen delta. The dots along the Gulf of Mexico "
            "and in Florida are red-brown, above minus 25 per mill. The East is lighter, between minus 25 and minus 75. The "
            "mountains of the West and Alaska are dark blue, below minus 100. Hawaii and Puerto Rico are red-brown.")
def river_map(c):
    for name, _, (x, y, w, h) in BOXES.values():
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="muted", width=0.5)
        c.text((x + w / 2, y - 0.22), name, size="footnotesize")
    for s, d in sorted(MEANS.items(), key=lambda t: STATIONS[t[0]]["longitude"]):
        c.point(place(STATIONS[s]), color=colour_of(d), r=1.9)
    x, y = 13.6, 6.3
    c.text((x - 0.15, y + 0.95), "$\\delta$ in ‰", pos="right", gap=0)
    for k, (a, b, colour) in enumerate(CLASSES):
        c.point((x, y + 0.4 - 0.5 * k), color=colour, r=3.2)
        words = f"above {a}" if k == 0 else f"below {b}" if k == 4 else f"{a} to {b}"
        c.text((x + 0.3, y + 0.4 - 0.5 * k), words.replace("-", "\\textminus "), pos="right", gap=0, size="footnotesize")
    assert (f"{weight(-25):.6f}", f"{weight(-100):.6f}") == ("1.007978", "1.007966")
