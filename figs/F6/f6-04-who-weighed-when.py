"""F6, Chapter 4, fig:phg-who-weighed. Who weighed what in 1630, 1673, 1756 and 1774."""

from _f6_04 import FULL, GREY, SOURCE, W, box, dot, figure, page, say, tint

ROWS = (("1630", "Brun, told by Rey", "open vessel", "x--x"), ("1673", "Boyle", "closed glass", "x--x"),
        ("1756", "Lomonosov", "closed glass", "-o--"), ("1774", "Lavoisier", "closed glass", "xxxx"))


@figure("f6-04-who-weighed-when", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table with four rows: 1630 Brun, open vessel; 1673 Boyle, closed glass; 1756 Lomonosov, closed glass; 1774 "
            "Lavoisier, closed glass. Four columns with marks: metal before, vessel closed after the fire, vessel opened, metal "
            "with calx. Brun and Boyle have marks in the first and the last column only. Lomonosov has one mark, a ring, at the "
            "closed vessel after the fire. Lavoisier has all four.")
def who_weighed_when(c):
    page(c, FULL, 2.75)
    xs = (6.0, 8.1, 10.2, 12.3)
    for x, words in zip(xs, (["the metal", "before"], ["closed,", "after the fire"], ["the glass", "opened"], ["the metal", "with its calx"]), strict=True):
        say(c, x, 6.4, words, lead=0.44)
    box(c, xs[1] - 1.0, 0.75, xs[1] + 1.0, 5.6, tint(SOURCE, 0.9), None)
    for k, (year, name, vessel, weighed) in enumerate(ROWS):
        y = 5.05 - 1.2 * k
        c.segment((0.1, y + 0.58), (W - 0.1, y + 0.58), color=GREY, width=0.6)
        say(c, 0.2, y, rf"\textbf{{{year}}}", pos="right", size="normalsize", color=SOURCE)
        say(c, 1.35, y + 0.22, [name, vessel], pos="right", lead=0.44)
        for x, mark in zip(xs, weighed, strict=True):
            if mark == "x":
                dot(c, x, y, r=0.17)
            elif mark == "o":
                c.circle((x, y), 0.17, n=30, color=SOURCE, fill="white", width=1.8)
            else:
                c.segment((x - 0.12, y), (x + 0.12, y), color=GREY, width=1.2)
    c.segment((0.1, 0.83), (W - 0.1, 0.83), color=GREY, width=0.6)
    dot(c, 0.4, 0.4, r=0.12)
    say(c, 0.65, 0.4, "weighed", pos="right")
    c.circle((2.6, 0.4), 0.12, n=30, color=SOURCE, fill="white", width=1.6)
    say(c, 2.85, 0.4, "told, without a number", pos="right")
    say(c, xs[1], 0.4, "decides about fire", color=SOURCE)
