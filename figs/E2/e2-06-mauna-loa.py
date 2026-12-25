"""E2, Chapter 6: CO2 at Mauna Loa month by month from 1958 to 2026."""

from _e2_06 import FINE, FULL, STUFF, Plot, figure, np, page, table, words

H = 3.2


@figure("e2-06-mauna-loa", size=(FULL, H), kind="graph",
        alt="A thin line with small teeth rises from 316 ppm in 1958 to 429 ppm in 2026, and gets a little steeper. A smooth line runs through its middle. An arrow under it marks one tooth in a small card: up in spring, down in summer, about six ppm.")
def draw(c):
    page(c, FULL, H)
    year, month, ppm = table("scripps-co2/extract/mauna-loa.csv", "year", "month", "filled_ppm")
    ok = ~np.isnan(ppm)
    t, ppm = (year + (month - 0.5) / 12)[ok], ppm[ok]
    p = Plot(c, (1.35, 1.25, 13.0, 7.4), (1956, 2028), (300, 440))
    p.axes(range(1960, 2021, 10), range(300, 441, 20), xlabel="year", ylabel="CO₂ in ppm, monthly mean")
    p.points(t, ppm, STUFF, 0.9)
    for y0 in (1960, 2000, 2025):
        k = (t >= y0) & (t < y0 + 1)
        v = float(ppm[k].mean())
        p.dots([y0 + 0.5], [v], 2.6)
        p.text(y0 + (1.2 if y0 < 2025 else -1.5), v - 9 if y0 < 2025 else v + 9, f"{y0}: {v:.0f}", pos="right" if y0 < 2025 else "left")
    c.polygon([(1.9, 4.35), (6.3, 4.35), (6.3, 7.2), (1.9, 7.2)], color="muted", fill="white", width=0.8)
    q = Plot(c, (2.3, 4.95, 6.0, 6.7), (2023, 2025), (416, 430))
    k = (t >= 2023) & (t < 2025.1)
    q.points(t[k], ppm[k], STUFF, 1.5)
    q.axes((2023, 2024, 2025), left=False)
    words(c, 4.1, 6.93, "two years, drawn larger", size=FINE)
