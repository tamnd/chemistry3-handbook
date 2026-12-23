"""F6, Chapter 1, fig:fcm-error. The idea "one place, one book" beside the places of the chapter with their dates."""

from _f6_01 import FULL, GREY, SLIP, SOURCE, WOOD, card, figure, land, page, say

PLACES = ((1, "Belovode, copper", "about 5000 BCE", (21.4, 44.3)), (2, "Egypt, blue", "about 3250 BCE", (31.5, 26.5)), (3, "Mijiaya, a drink", "about 3000 BCE", (109.1, 34.3)),
          (4, "Assur, perfume", "about 1230 BCE", (43.3, 35.5)), (5, "Timna, copper", "about 1000 BCE", (35.0, 30.6)), (6, "Kodumanal, steel", "about 300 BCE", (77.5, 11.1)),
          (7, "Zawar, zinc", "from about 1100", (73.7, 24.4)), (8, "Basel, the book", "1556", (7.6, 47.6)), (9, "Niari Basin, copper", "about 1450 to 1650", (13.5, -4.2)))


def number(c, x, y, k):
    colour = SLIP if k == 8 else SOURCE
    c.circle((x, y), 0.2, color=colour, fill=colour, width=0.6)
    say(c, x, y, rf"\textbf{{{k}}}", color="white")


@figure("f6-01-error-first-chemist", size=(FULL, 3.45), aspect="auto", kind="map",
        alt="Left the wrong idea: a book with the year 1556 and the words here chemistry begins. Right a map with nine numbered places. Belovode about 5000 BCE, Egypt about 3250 BCE, Mijiaya about 3000 "
            "BCE, Assur about 1230 BCE, Timna about 1000 BCE, Kodumanal about 300 BCE, Zawar from about 1100, Basel with the book 1556, the Niari Basin about 1450 to 1650.")
def error(c):
    page(c, FULL, 3.45)
    card(c, 0.05, 0.1, 3.5, 8.65, SLIP, 0.97)
    say(c, 1.78, 8.2, "the idea", color=SLIP)
    c.polygon([(0.75, 4.2), (2.65, 4.2), (2.65, 6.8), (0.75, 6.8)], color=WOOD, fill="#F6ECD2", width=1.2)
    c.polygon([(2.65, 4.2), (2.85, 4.4), (2.85, 7.0), (0.95, 7.0), (0.75, 6.8), (2.65, 6.8)], color=WOOD, fill="white", width=1.0)
    for k in range(3):
        c.segment((1.0, 5.1 - 0.25 * k), (2.4, 5.1 - 0.25 * k), color=WOOD, width=0.7)
    say(c, 1.7, 5.95, r"\textbf{1556}")
    say(c, 1.78, 3.3, ["one place, one book:", "here chemistry begins"], color=SLIP)
    card(c, 3.75, 0.1, 13.4, 8.65, SOURCE, 0.985)
    say(c, 8.6, 8.2, "the places of this chapter", color=SOURCE)
    at, h = land(c, 3.95, 2.5, 9.25, window=(-15, 122, -14, 57), stretch=1.1)
    for k, name, date, place in PLACES:
        number(c, *at(*place), k)
        col, row = (k - 1) // 3, (k - 1) % 3
        x, y = 4.15 + 3.13 * col, 2.12 - 0.72 * row
        number(c, x, y - 0.14, k)
        say(c, x + 0.3, y, [name, date], pos="right", lead=0.33, size="scriptsize")
