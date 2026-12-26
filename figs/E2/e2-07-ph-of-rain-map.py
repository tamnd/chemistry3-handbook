"""E2, Chapter 7: the pH of the rain over the USA in 1985 and in 2025, in squares of 40 kilometres."""

from _e2_07 import FINE, FULL, INK, figure, mosaic, page, rows, words

H = 2.75
CLASSES = ((0.0, 4.4, "#7F1D1D", "under 4.4"), (4.4, 4.7, "#D94801", "4.4 to 4.7"), (4.7, 5.0, "#FDAE6B", "4.7 to 5.0"), (5.0, 5.3, "#FEE9B8", "5.0 to 5.3"),
           (5.3, 5.6, "#9ECAE1", "5.3 to 5.6"), (5.6, 9.0, "#2171B5", "5.6 or more"))
K = 6.45 / 4600                                  # centimetres for one kilometre
HUBBARD = (1922.5, 2574.8)                       # 43.94 north, 71.70 west, on the same projection as the squares


@figure("e2-07-ph-of-rain-map", size=(FULL, H), kind="map",
        alt="Two maps of the USA beside each other, made of small squares in six colours for the pH, with a key under them. In 1985 the north-east is dark red, with a pH under 4.4, and the colour fades towards the west, where it is blue, above 5.3. In 2025 no square is under 5.0, and nearly the whole map is blue. A ring marks Hubbard Brook in New Hampshire.")
def draw(c):
    page(c, FULL, H)
    squares_ = rows("E2/nadp-rain/extract/map-ph.csv")
    for x0, year in ((3.32, 1985), (10.14, 2025)):
        at = lambda x, y: (x0 + K * (x + 70), 1.3 + K * (y - 300))
        words(c, x0, 6.55, r"\large " + str(year))
        for low, high, color, _ in CLASSES:
            here = [at(float(r["x_km"]), float(r["y_km"])) for r in squares_ if r[f"ph_{year}"] and low <= float(r[f"ph_{year}"]) < high]
            if here:
                mosaic(c, here, 40 * K, color)
        a, b = at(*HUBBARD)
        c.circle((a, b), 0.15, color=INK, fill=None, width=3.6)
        c.circle((a, b), 0.15, color="white", fill=None, width=1.8)
        c.segment((a - 0.06, b + 0.2), (a - 0.35, 5.75), color=INK, width=0.7)
        words(c, a - 0.3, 5.95, "Hubbard Brook", size=FINE)
    for k, (_, _, color, name) in enumerate(CLASSES):
        x = 0.85 + 2.02 * k
        c.polygon([(x, 0.18), (x + 0.32, 0.18), (x + 0.32, 0.5), (x, 0.5)], fill=color, color=INK, width=0.5)
        words(c, x + 0.4, 0.34, name, pos="right", size=FINE)
    words(c, 0.05, 0.34, "pH", pos="right")
