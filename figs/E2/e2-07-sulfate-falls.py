"""E2, Chapter 7: the sulfur dioxide of the USA, and the sulfate and the pH of the rain at Hubbard Brook, from 1985 to 2025."""

from _e2_07 import AIR, FULL, IONS, STUFF, Plot, figure, page, rows, squares, tint, words

H = 3.5
PANELS = ((5.95, 8.15, 0, 25, (0, 10, 20), "sulfur dioxide, million tonnes in a year, the whole USA"), (3.45, 5.3, 0, 2.5, (0, 1, 2), "sulfate in the rain, mg in a litre, Hubbard Brook"),
          (0.75, 2.8, 4.2, 5.4, (4.2, 4.6, 5.0, 5.4), "pH of the rain, Hubbard Brook"))


@figure("e2-07-sulfate-falls", size=(FULL, H), kind="graph",
        alt="Three graphs above each other with the same years. Above, bars for sulfur dioxide: 21 million tonnes in 1985, 21 in 1990, falling to 1.4 in 2024. In the middle, dots for the sulfate in the rain: from 2.1 milligrams in a litre to 0.2. Below, dots for the pH: from 4.34 to 5.27, with gaps in 2017 and 2022.")
def draw(c):
    page(c, FULL, H)
    here = [r for r in rows("E2/nadp-rain/extract/places.csv") if r["place"].startswith("Hubbard")]
    gas_ = [(int(r["year"]), float(r["so2_million_tonnes"])) for r in rows("E2/us-sulfur/extract/so2-nox.csv") if int(r["year"]) > 1984]
    series = (gas_, [(int(r["year"]), float(r["sulfate_mg_l"])) for r in here if r["sulfate_mg_l"]], [(int(r["year"]), float(r["ph"])) for r in here if r["ph"]])
    for k, ((y0, y1, low, high, ticks, name), data) in enumerate(zip(PANELS, series, strict=True)):
        p = Plot(c, (0.95, y0, 13.2, y1), (1983.8, 2026.2), (low, high))
        squares(c, p, range(1985, 2026, 5), ticks)
        p.axes(range(1985, 2026, 5) if k == 2 else (), ticks, fy="{:.1f}" if k == 2 else "{:g}", fx="{:.0f}")
        words(c, 13.1, y1 + 0.02 if k < 2 else y0 + 0.28, name, pos="left")
        if k == 0:
            for x, y in data:
                a, b = p.at(x, y)
                c.polygon([(a - 0.1, y0), (a + 0.1, y0), (a + 0.1, b), (a - 0.1, b)], fill=tint(AIR, 0.35), color=AIR, width=0.6)
        else:
            p.dots(*zip(*data, strict=True), 2.0, IONS["SO4"][1] if k == 1 else STUFF)
