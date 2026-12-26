"""F6, Chapter 14, fig:wim-count. The people in the lists of Chapters 1 to 13: men, women, lines without a name, and the places."""

from collections import Counter

from _f6_14 import FULL, GREY, INK, NONE, SOFT, SOURCE, WOMAN, bar, bold, figure, names, page, rect, say, tint

KINDS = (("man", tint(INK, 0.6), "men"), ("woman", WOMAN, "women"), ("no name", NONE, "no name"), ("not known", SOFT, "not known"))


@figure("f6-14-count-of-this-volume", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Thirteen bars, one for each chapter, from 9 to 47 lines, with the parts men, women, no name, not known. In all 241 men, 53 women, 27 without a name, 2 not known. On the right four bars for the places: Europe 244, North America 18, elsewhere 58, not known 3.")
def count(c):
    page(c, FULL, 2.6)
    rs = names()
    say(c, 0.1, 6.3, bold("people in each chapter"), pos="right")
    for n in range(1, 14):
        k = Counter(r["who"] for r in rs if int(r["chapter"]) == n)
        x, y = 0.8, 5.85 - 0.385 * (n - 1)
        say(c, 0.6, y, str(n), pos="left", color=GREY)
        for key, colour, _ in KINDS:
            w = 0.135 * k[key]
            if w:
                rect(c, x, y - 0.14, x + w, y + 0.14, None, colour, 0)
            x += w
        say(c, x + 0.1, y, str(sum(k.values())), pos="right", color=GREY)
    for k, (key, colour, words) in enumerate(KINDS):
        x = 0.8 + (0, 1.6, 3.5, 5.7)[k]
        rect(c, x, 0.42, x + 0.26, 0.68, None, colour, 0)
        say(c, x + 0.36, 0.55, words, pos="right", color=GREY)
    say(c, 8.6, 6.3, bold("where they worked"), pos="right")
    where = Counter(r["place"] for r in rs)
    for k, (key, words) in enumerate((("Europe", "Europe"), ("North America", "North America"), ("elsewhere", "elsewhere"), ("not known", "not known"))):
        y = 5.5 - 1.05 * k
        say(c, 8.6, y + 0.36, words, pos="right", color=GREY)
        bar(c, 8.6, y, 0.0155 * where[key], 0.32, SOURCE if key == "elsewhere" else tint(INK, 0.6), after=str(where[key]))
