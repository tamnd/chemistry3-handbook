"""O2, Chapter 4, fig:gri-story. Three steps on the way to the reagent: 1849, 1898, 1900."""

from _o2 import page, tint
from _o2_04 import GREY, field, say

from chb.figlib import FULL, figure

H = 2.7
METAL, HALIDE, KETONE = "#4B5563", "#B45309", "#1D4ED8"


@figure("o2-04-victor-grignard-1900", size=(FULL, H), kind="story",
        alt="Three panels. 1849, Frankland: a card C-Zn. 1898, Barbier: three cards, metal, haloalkane and ketone, go together into one box, with the words: worked once. 1900, Grignard: metal and "
            "haloalkane go into the first box, and only then comes the ketone at a second box, with the words: works each time.")
def story(c):
    page(c, FULL, H)
    for x, wide, year, who in ((0.05, 3.3, "1849", "Frankland"), (3.5, 3.9, "1898", "Barbier"), (7.55, 5.85, "1900", "Grignard")):
        field(c, x, 0.05, x + wide, 6.75)
        say(c, x + 0.2, 6.35, year, pos="right")
        say(c, x + wide - 0.2, 6.35, who, "mutedtext", "left")

    def card(x, y, words, colour, w=1.6):
        c.rounded_rect(x - w / 2, y - 0.27, x + w / 2, y + 0.27, 0.08, color=colour, width=0.9, fill=tint(colour, 0.85))
        say(c, x, y, words, colour, size="footnotesize")

    def vessel(x, y, w, h=1.3):
        c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.2)

    c.label((1.7, 3.7), r"\mathrm{C{-}Zn}", pos="center")
    say(c, 1.7, 2.0, "carbon and zinc,", "mutedtext")
    say(c, 1.7, 1.55, "burns in air", "mutedtext")
    for k, (words, colour) in enumerate((("metal", METAL), ("haloalkane", HALIDE), ("ketone", KETONE))):
        card(4.45, 5.45 - 0.7 * k, words, colour, 1.75)
        c.arrow((5.35, 5.45 - 0.7 * k), (6.0, 3.65 + 0.12 * (1 - k)), color=GREY, width=0.9)
    vessel(6.1, 2.2, 1.7)
    say(c, 5.45, 1.55, "all together:", "mutedtext")
    say(c, 5.45, 1.1, "once it worked", "mutedtext")
    card(8.65, 5.45, "metal", METAL, 1.75)
    card(8.65, 4.75, "haloalkane", HALIDE, 1.75)
    card(11.7, 5.1, "ketone", KETONE, 1.75)
    vessel(8.65, 2.2, 1.7)
    vessel(11.7, 2.2, 1.7)
    c.arrow((8.65, 4.4), (8.65, 3.0), color=GREY, width=0.9)
    c.arrow((11.7, 4.75), (11.7, 3.0), color=GREY, width=0.9)
    c.arrow((9.65, 2.6), (10.7, 2.6), color="ink", width=1.1)
    say(c, 8.65, 1.55, "first the reagent,", "mutedtext")
    say(c, 11.7, 1.55, "then the partner:", "mutedtext")
    say(c, 10.2, 0.9, "it works each time")
