"""F6, Chapter 2, fig:alc-books-under-a-name. The list of the Jabir texts counted in three ways (Haq 1990, pages 19 and 20), and the time
between the life that is told and the first witnesses."""

from _f6_02 import FULL, GREY, SLIP, SOURCE, W, card, figure, page, say, span, when

YEARS = 40
ROWS = (("numbers on the list", "2,982", 2982, "one book every five days"), ("titles, without gaps", "about 500", 500, "one title in four weeks"),
        ("leaves in these titles", "about 1,500", 1500, "one leaf every ten days"))


@figure("f6-02-books-under-a-name", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Three boxes count one list. Numbers on the list 2,982, that is one book every five days for 40 years. Titles without gaps about 500, one in four weeks. Leaves about 1,500, one every ten days. "
            "Below a line of time from 700 to 1000: the life of Jabir as told, about 721 to 815, then al-Razi, who died in 925 and quoted him, and the catalogue of 987.")
def books(c):
    page(c, FULL, 2.75)
    days = [YEARS * 365 / n for _, _, n, _ in ROWS]
    assert 4.8 < days[0] < 5 and 28 < days[1] < 30 and 9.5 < days[2] < 10
    for k, (unit, number, _, words) in enumerate(ROWS):
        x0 = 0.1 + 4.45 * k
        colour = SLIP if k == 0 else SOURCE
        card(c, x0, 4.1, x0 + 4.25, 6.85, colour, 0.94)
        say(c, x0 + 2.12, 6.4, unit)
        say(c, x0 + 2.12, 5.65, r"\textbf{" + number + "}", color=colour, size="normalsize")
        say(c, x0 + 2.12, 4.95, "in 40 years:", color=GREY)
        say(c, x0 + 2.12, 4.5, words)
    at = when(c, 0.7, W - 0.7, 1.05, 700, 1000, (700, 750, 800, 850, 900, 950, 1000))
    span(c, at(721), at(815), 1.7, GREY, 0.45, known=False)
    say(c, at(768), 1.7, "the life, as told", color=GREY)
    for year, words in ((925, ["al-Razi, who", "quotes him, dies"]), (987, ["the catalogue", "of Baghdad"])):
        c.circle((at(year), 1.55), 0.11, color=SOURCE, fill=SOURCE, width=0.4)
        c.segment((at(year), 1.65), (at(year), 2.2), color=SOURCE, width=0.7)
        say(c, at(year), 2.95, words, color=SOURCE)
    say(c, at(868), 1.7, "no witness that we know", color=GREY, size="scriptsize")
