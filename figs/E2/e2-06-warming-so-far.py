"""E2, Chapter 6: the measured warming of each year from 1850 to 2025, and the part that comes from people."""

from _e2_06 import FINE, FULL, STUFF, Plot, figure, np, page, table

H = 3.1


@figure("e2-06-warming-so-far", size=(FULL, H), kind="graph",
        alt="Dots for each year scatter by about 0.2 degrees around zero until 1920, rise a little to 1940, stay level until 1970, and climb to 1.5 in 2024 and 1.4 in 2025. A smooth line, made by people, runs through them and ends at 1.37.")
def draw(c):
    page(c, FULL, H)
    year, seen, people = table("climate-indicators/extract/warming.csv", "year", "observed_C", "made_by_people_C")
    p = Plot(c, (1.35, 1.25, 13.0, 7.1), (1846, 2028), (-0.4, 1.6))
    p.axes(range(1850, 2026, 25), (-0.4, 0, 0.4, 0.8, 1.2, 1.6), xlabel="year", ylabel="degrees above the mean of 1850 to 1900", zero=True)
    p.dots(year, seen, 1.7)
    ok = ~np.isnan(people)
    p.points(year[ok], people[ok], STUFF, 1.9)
    p.show("measured, year by year", (1905, 0.55), 1939, 0.22, pos="center")
    c.segment(p.at(1978, 0.99), p.at(1997, 0.74), color=STUFF, width=0.7)
    p.text(1948, 1.07, "calculated to come from people", STUFF)
    p.text(2016, 1.51, "2024", pos="left", size=FINE)
