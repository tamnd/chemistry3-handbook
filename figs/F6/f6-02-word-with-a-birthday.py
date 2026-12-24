"""F6, Chapter 2, fig:alc-word-birthday. The word of ex:alc-date-a-text, its birthday, and the years that are left for the text."""

from _f6_02 import FULL, GREY, SLIP, SOURCE, TODAY, W, figure, page, say, span, when


@figure("f6-02-word-with-a-birthday", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="A line of time from 780 to 960. About 815 the man on the title page dies. About 850 the word is made. In 925 a writer dies who quotes the text. "
            "Only the years between 850 and 925 are left for the text, and the man lies outside of them.")
def birthday(c):
    page(c, FULL, 2.2)
    at = when(c, 0.7, W - 0.7, 1.0, 780, 960, (780, 820, 860, 900, 940))
    for a, b in ((780, 850), (925, 958)):
        c.polygon([(at(a), 1.05), (at(b), 1.05), (at(b), 3.5), (at(a), 3.5)], color=None, fill="#EEF0F3")
    span(c, at(850), at(925), 1.75, TODAY, 0.45)
    say(c, at(887.5), 1.75, "the text is from here", color=TODAY)
    say(c, at(832.5), 2.95, ["too early:", "no such word"], color=GREY)
    say(c, at(941.5), 2.95, ["too late: it is", "quoted before"], color=GREY)
    for year, x, words, colour in ((815, 815, ["about 815: the man on", "the title page dies"], SLIP), (850, 858, ["about 850:", "the word is made"], SOURCE),
                                   (925, 925, ["925: a writer dies", "who quotes the text"], SOURCE)):
        c.segment((at(year), 1.05), (at(year), 4.1), color=colour, width=1.0, dash="dashed")
        c.circle((at(year), 1.0), 0.11, color=colour, fill=colour, width=0.4)
        say(c, at(x), 4.85, words, color=colour)
