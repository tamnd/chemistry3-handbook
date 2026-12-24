"""F6, Chapter 5, fig:tpo-revolutions. The years 1787 to 1795 in chemistry and in France."""

from _f6_05 import FULL, INK, RED, SOURCE, W, box, figure, page, say, span, tint, when


@figure("f6-05-revolution-and-revolution", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A line of the years 1787 to 1795. Above it, chemistry: 1788 Kirwan in French, 1789 the book, 1790 the English book, "
            "1792 her second translation. Under it, France: 14 July 1789 the Bastille falls, 8 August 1793 the academies are "
            "closed, 8 May 1794 Lavoisier is executed.")
def revolution_and_revolution(c):
    page(c, FULL, 2.9)
    LINE = 3.7
    box(c, 0.1, LINE + 0.12, W - 0.1, 7.2, tint(SOURCE, 0.94))
    box(c, 0.1, 0.15, W - 0.1, LINE - 0.62, tint(RED, 0.94))
    say(c, 0.3, 6.85, r"\textbf{in chemistry}", pos="right", color=SOURCE)
    say(c, 0.3, 0.5, r"\textbf{in France}", pos="right", color=RED)
    at = when(c, 0.9, 12.7, LINE, 1787, 1795, ticks=range(1787, 1796))
    for year, words, y in ((1788, ["Kirwan", "in French"], 5.0), (1789, ["the book"], 6.1), (1790, ["the English", "book"], 5.0), (1792, ["her second", "translation"], 5.0)):
        span(c, at(year) + 0.03, at(year + 1) - 0.03, LINE + 0.35, SOURCE, h=0.26)
        x = at(year + 0.5)
        c.segment((x, LINE + 0.5), (x, y - 0.3 - 0.44 * (len(words) - 1)), color=SOURCE, width=0.8)
        say(c, x, y, words, color=INK, lead=0.44)
    for year, words, y in ((1789 + 6.45 / 12, ["14 July 1789:", "the Bastille falls"], 2.1), (1793 + 7.25 / 12, ["8 August 1793:", "the academies are closed"], 2.45), (1794 + 4.25 / 12, ["8 May 1794:", "Lavoisier is executed"], 1.05)):
        x = at(year)
        c.segment((x, LINE), (x, y + 0.25), color=RED, width=0.9)
        c.circle((x, LINE), 0.1, n=24, color=RED, fill=RED)
        left = year > 1793
        say(c, x + (-0.15 if left else 0), y, words, pos="left" if left else "center", lead=0.44)
