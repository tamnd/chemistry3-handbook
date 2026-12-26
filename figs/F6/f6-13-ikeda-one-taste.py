"""F6, Chapter 13, fig:nmt-ikeda. A bowl of broth, a question, a crystal with one taste."""

from _f6_13 import FULL, GREY, SOFT, SOURCE, WOOD, bold, box, figure, math, page, say, tint

TASTES = ("sweet", "sour", "salty", "bitter")


@figure("f6-13-ikeda-one-taste", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="Left a bowl of broth with a strip of kelp in it. In the middle a card with five lines: sweet, sour, salty, bitter, each crossed out, and a question mark. Right a few clear crystals with the word umami, 1908. Under the three "
            "stand the words: everybody knew it; which substance; one substance that has it.")
def taste(c):
    page(c, FULL, 2.4)
    bowl = [(2.1 + 1.6 * math.cos(math.pi * (1 + k / 24)), 4.1 + 1.75 * math.sin(math.pi * (1 + k / 24))) for k in range(25)]
    c.polygon(bowl, color=WOOD, fill=tint(WOOD, 0.75), width=1.4)
    c.polygon([(1.5, 2.5), (2.7, 2.5), (2.85, 2.15), (1.35, 2.15)], color=WOOD, fill=tint(WOOD, 0.75), width=1.4)
    c.polygon([(2.1 + 1.6 * math.cos(2 * math.pi * k / 48), 4.1 + 0.36 * math.sin(2 * math.pi * k / 48)) for k in range(48)], color=WOOD, fill="#E9D9A8", width=1.4)
    c.polygon([(1.1, 4.05), (1.5, 4.2), (2.0, 4.08), (2.5, 4.22), (3.0, 4.1), (2.95, 3.98), (2.5, 4.08), (2.0, 3.94), (1.5, 4.06), (1.15, 3.93)], color="#3F6212", fill="#4D7C0F", width=0.6)
    for x in (1.5, 2.1, 2.7):
        c.path([(x + 0.09 * math.sin(4.2 * t), 4.65 + t) for t in (k / 12 for k in range(13))], color=SOFT, width=1.6)
    box(c, 5.0, 2.0, 8.2, 5.7, GREY, "white", 0.9)
    for k, name in enumerate(TASTES):
        y = 5.3 - 0.55 * k
        say(c, 6.1, y, name, color=GREY)
        c.segment((5.45, y), (6.75, y), color=GREY, width=1.1)
        say(c, 7.5, y, "no", color=GREY)
    say(c, 6.6, 2.55, bold("and this one?"), color=SOURCE, size="small")
    for x, y, s in ((10.4, 3.0, 1.0), (11.5, 2.75, 0.75), (12.2, 3.25, 1.1), (11.1, 3.75, 0.85)):
        c.polygon([(x - 0.28 * s, y), (x - 0.12 * s, y - 0.5 * s), (x + 0.16 * s, y - 0.5 * s), (x + 0.3 * s, y), (x + 0.12 * s, y + 0.55 * s), (x - 0.14 * s, y + 0.55 * s)], color=SOURCE, fill=tint(SOURCE, 0.88), width=1.1)
        c.segment((x - 0.12 * s, y - 0.5 * s), (x - 0.02 * s, y + 0.55 * s), color=SOURCE, width=0.6)
    say(c, 11.3, 5.25, [bold("umami"), "1908"], color=SOURCE, size="small", lead=0.5)
    for a, b in ((4.0, 4.7), (8.5, 9.3)):
        c.arrow((a, 3.6), (b, 3.6), color=GREY, width=2.0)
    for x, words in ((2.1, ["everybody knew the taste"]), (6.6, ["which substance is it?"]), (11.3, ["a salt of glutamic acid"])):
        say(c, x, 1.35, words)
    say(c, 6.73, 0.45, "The question in the middle is what he added.", color=GREY)
