"""T4, Chapter 5: people and nitrogen in fertilizer over the years"""

from _t4_05 import data, figure, FULL, GREY, NITROGEN, page, plot, words

H = 2.75


@figure("t4-05-people-and-nitrogen", size=(FULL, H), kind="graph", aspect="auto",
        alt="Two graphs. On the left the people of the world from 1.6 thousand million in 1900 over 3.06 in 1961 to 8.09 in 2023. On the right the nitrogen in fertilizer from 11.5 million tonnes in 1961 to 112 in 2023.")
def f(c):
    page(c, FULL, H)
    rows = [r for r in data("T4", "people-and-nitrogen", "extract", "world.csv") if r["people"]]
    a = plot(c, (1.0, 1.5, 6.1, 5.4), (1900, 2023), (0, 10), (1900, 1950, 2000), (0, 2, 4, 6, 8, 10), "year", "")
    b = plot(c, (8.1, 1.5, 13.0, 5.4), (1961, 2023), (0, 125), (1961, 1980, 2000, 2020), (0, 25, 50, 75, 100, 125), "year", "")
    words(c, 0.3, 6.15, ["people,", "thousand million"], pos="right", colour="mutedtext")
    words(c, 7.3, 6.15, ["nitrogen in fertilizer,", "million tonnes a year"], pos="right", colour="mutedtext")
    c.path([a(int(r["year"]), int(r["people"]) / 1e9) for r in rows], color=GREY, width=2.2)
    tonnes = [(int(r["year"]), int(r["fertilizer_nitrogen_t"]) / 1e6) for r in rows if r["fertilizer_nitrogen_t"]]
    c.path([b(*p) for p in tonnes], color=NITROGEN, width=2.2)
    assert round(tonnes[0][1], 1) == 11.5 and round(tonnes[-1][1]) == 112
    words(c, *a(1961, 4.6), "1961: 3.06", pos="left")
    words(c, *a(2004, 8.2), "2023: 8.09", pos="left")
    c.circle(a(1961, 3.06), 0.09, fill=GREY, color=GREY)
    c.circle(a(2023, 8.09), 0.09, fill=GREY, color=GREY)
    c.circle(b(*tonnes[0]), 0.09, fill=NITROGEN, color=NITROGEN)
    c.circle(b(*tonnes[-1]), 0.09, fill=NITROGEN, color=NITROGEN)
    words(c, *b(1965, 8), "1961: 11.5", pos="right", colour=NITROGEN)
    words(c, *b(2010, 116), "2023: 112", pos="left", colour=NITROGEN)
