"""T4, Chapter 13: a check question about three links"""

from _t4_13 import arrow, ENERGY, figure, firm, FULL, GREY, page, pipe, says, WATER, words, works

H = 2.35


@figure("t4-13-check-who-would-pay", size=(FULL, H), kind="drawing",
        alt="Three links. A: a power station gives steam of 200 °C over 300 metres to a paper mill; the pipe costs 3 million and saves 2 million a year. B: a brewery gives water of 35 °C over 6 kilometres to a greenhouse; the pipe costs 4 million and saves 0.1 million a year. C: a steel works gives slag by truck over 2 kilometres to a cement maker; it saves 1 million a year but needs a permit.")
def f(c):
    page(c, FULL, H)
    rows = (("A", "power station", "steam of 200 °C, 300 m", "paper mill", "pipe 3 million, saves 2 million a year", ENERGY),
            ("B", "brewery", "water of 35 °C, 6 km", "greenhouse", "pipe 4 million, saves 0.1 million a year", WATER),
            ("C", "steel works", "slag, 2 km by truck", "cement maker", "saves 1 million a year, but needs a permit", "#8A5A2B"))
    for k, (name, left, what, right, money, ink) in enumerate(rows):
        y = 5.1 - 1.75 * k
        words(c, 0.35, y, name)
        a = firm(c, 2.2, y, left, GREY, 2.7, 0.9)
        b = firm(c, 11.9, y, right, GREY, 2.7, 0.9)
        arrow(c, [(3.55, y), (10.55, y)], colour=ink, width=1.8)
        words(c, 7.05, y + 0.3, what, colour=ink)
        words(c, 7.05, y - 0.32, money, colour="mutedtext")
    says(c, 13.3, 0.25, "invented")
