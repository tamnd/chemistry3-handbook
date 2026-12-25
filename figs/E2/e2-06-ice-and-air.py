"""E2, Chapter 6: CO2 from the year 13 to 2020, from ice and from air."""

from _e2_06 import FULL, STUFF, WATER, Plot, figure, np, page, table

H = 3.2


@figure("e2-06-ice-and-air", size=(FULL, H), kind="graph",
        alt="Hollow dots lie on a level near 280 ppm from the year 13 to about 1750 and then rise. At a dashed upright line at 1958 a full line takes over from them and climbs almost straight up to 412 ppm in 2020.")
def draw(c):
    page(c, FULL, H)
    year, ppm = table("scripps-co2/extract/ice-and-air.csv", "year", "co2_ppm")
    p = Plot(c, (1.35, 1.25, 13.0, 7.35), (0, 2060), (260, 420))
    p.axes(range(0, 2001, 250), range(260, 421, 20), xlabel="year", ylabel="CO₂ in ppm")
    k = year < 1959
    p.dots(year[k], ppm[k], 1.6, WATER, hollow=True)
    p.points(year[~k], ppm[~k], STUFF, 2.0)
    p.upright(1958.5, 260, 420, "muted", 0.8)
    p.text(1935, 408, "instruments at two", STUFF, pos="left")
    p.text(1935, 399, "stations, from 1959 on", STUFF, pos="left")
    p.text(700, 299, "air from the ice of Law Dome", WATER)
    p.show("1750", (1660, 319), 1750, float(np.interp(1750, year, ppm)) + 1.5, pos="left")
