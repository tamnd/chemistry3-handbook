"""F6, Chapter 13, fig:nmt-sold. The numbers that two sources print about nylon in 1940, sorted by what is counted."""

from _f6_13 import FULL, GREY, SOFT, SOURCE, bold, box, dot, figure, page, rect, say, tint

CARDS = (("a mass, in the year", "2.6 million pounds", "a museum page", "of nylon made"), ("money, in the year", "9 million dollars", "a museum page", "for all of this nylon"),
         ("pieces, in the first year", "64 million pairs", "an encyclopedia", "of stockings sold"), ("money for one pair", "1.15 dollars", "a museum page", "in the shop"))
assert round(4.27 / 2.79, 2) == 1.53


@figure("f6-13-nylon-sold-in-1940", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Four cards with numbers as printed. A mass in the year: 2.6 million pounds. Money in the year: 9 million dollars. Pieces in the first year: 64 million pairs. Money for one pair: 1.15 dollars. Under them two bars for the money for "
            "one pound: nylon 4.27 dollars, silk 2.79 dollars.")
def sold(c):
    page(c, FULL, 2.65)
    for k, (what, number, who, of) in enumerate(CARDS):
        x = 0.05 + 3.38 * k
        box(c, x, 3.35, x + 3.22, 6.6, GREY, "white", 0.8)
        say(c, x + 1.61, 6.2, what, color=GREY)
        c.segment((x + 0.2, 5.9), (x + 3.02, 5.9), color=SOFT, width=0.8)
        say(c, x + 1.61, 5.25, bold(number), color=SOURCE)
        say(c, x + 1.61, 4.75, of)
        dot(c, x + 0.38, 3.75, "source")
        say(c, x + 0.6, 3.75, who, pos="right", color=GREY)
    say(c, 0.05, 2.85, "money for one pound of thread (an encyclopedia)", pos="right", color=GREY)
    for y, name, v in ((1.85, "nylon", 4.27), (0.85, "silk", 2.79)):
        say(c, 1.35, y + 0.3, name, pos="left")
        rect(c, 1.55, y, 1.55 + 2.0 * v, y + 0.62, SOURCE, tint(SOURCE, 0.55 if name == "nylon" else 0.85), 0.9)
        say(c, 1.7 + 2.0 * v, y + 0.3, f"{v} dollars", pos="right", color=SOURCE)
    c.segment((1.55, 0.6), (1.55, 2.6), color=GREY, width=1.1)
    say(c, 13.4, 0.25, "all numbers as printed", pos="left", color=GREY)
