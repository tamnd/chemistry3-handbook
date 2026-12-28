"""T4, Chapter 5: people fed with and without nitrogen from works"""

from _t4_05 import BACK, data, figure, FULL, GREY, NITROGEN, page, plot, says, tint, words, works

H = 2.7


@figure("t4-05-people-with-and-without", size=(FULL, H), kind="graph", aspect="auto",
        alt="People from 1900 to 2023. The lower part, fed without nitrogen from works, grows from 1.6 to 4.1 thousand million. The upper part, fed with it, is 8 percent of all in 1950, 44 percent in 2000 and 48 percent in 2020.")
def f(c):
    page(c, FULL, H)
    rows = [r for r in data("T4", "people-and-nitrogen", "extract", "world.csv") if r["people"]]
    at = plot(c, (1.4, 1.7, 10.6, 5.85), (1900, 2023), (0, 9), (1900, 1920, 1940, 1960, 1980, 2000, 2020), (0, 2, 4, 6, 8), "year", "people, thousand million")
    top = [(int(r["year"]), int(r["people"]) / 1e9) for r in rows]
    low = [(int(r["year"]), (int(r["people"]) - int(r["fed_with_works_nitrogen"] or 0)) / 1e9) for r in rows]
    c.polygon([at(*p) for p in low] + [at(2023, 0), at(1900, 0)], fill=tint(GREY, 0.6), color=None, layer=BACK)
    c.polygon([at(*p) for p in top] + [at(*p) for p in low[::-1]], fill=tint(NITROGEN, 0.5), color=None, layer=BACK)
    c.path([at(*p) for p in low], color=GREY, width=1.6)
    c.path([at(*p) for p in top], color=NITROGEN, width=2.0)
    a, b = dict(top), dict(low)
    assert [round(a[y] - b[y], 2) for y in (1950, 2000, 2020)] == [0.20, 2.72, 3.79] and round(b[2020], 1) == 4.1
    words(c, *at(2001, 1.5), "without a works")
    words(c, 10.8, 5.0, ["with nitrogen", "from a works"], pos="right", colour=NITROGEN)
    for k, y in enumerate((1950, 2000, 2020)):
        words(c, 10.8, 3.6 - 0.45 * k, f"{y}: {100 * (a[y] - b[y]) / a[y]:.0f} \\%", pos="right", colour=NITROGEN)
    says(c, 13.3, 0.3, "model, and not a count")
