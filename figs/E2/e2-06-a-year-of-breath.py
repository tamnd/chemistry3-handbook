"""E2, Chapter 6: the months of 2025 at Mauna Loa and at the South Pole."""

from _e2_06 import FINE, FULL, STUFF, WATER, Plot, figure, np, page, table, words

H = 3.0


@figure("e2-06-a-year-of-breath", size=(FULL, H), kind="graph",
        alt="Two lines over the months of 2025. Mauna Loa rises from January to a top in May, falls until September and rises again, a swing of about six ppm. The South Pole lies lower and moves little: it falls a little until March, then rises slowly until October. Its February is missing.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.35, 1.25, 10.4, 6.9), (0.5, 12.5), (420, 432))
    p.axes((), range(420, 433, 2), ylabel="CO₂ in ppm, 2025")
    for m, name in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1):
        p.text(m, 419.1, name, size=FINE)
        c.segment((p.at(m, 0)[0], 1.16), (p.at(m, 0)[0], 1.25), width=0.6)
    words(c, 5.9, 0.35, "month")
    for file, color, name, at in (("mauna-loa", STUFF, "Mauna Loa,|20° north", 428.2), ("south-pole", WATER, "South Pole,|90° south", 424.4)):
        year, month, ppm = table(f"scripps-co2/extract/{file}.csv", "year", "month", "co2_ppm")
        k = year == 2025
        m, v = month[k], ppm[k]
        good = ~np.isnan(v)
        p.points(m[good], v[good], color, 1.3)
        p.dots(m[good], v[good], 2.8, color)
        for n, line in enumerate(name.split("|")):
            words(c, 10.65, p.at(0, v[good][-1])[1] - 0.46 * n, line, color, pos="right")
    p.show("the leaves of the north grow", (7.7, 430.4), 7.2, 427.6, pos="right")
