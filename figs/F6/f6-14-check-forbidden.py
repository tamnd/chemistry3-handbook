"""F6, Chapter 14, fig:wim-check-forbidden. Three doors, a law, a rule, a habit, and the three sentences of the check question."""

from _f6_14 import FULL, GREY, SOURCE, bold, box, door, figure, page, say


@figure("f6-14-check-forbidden", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="Three shut doors: a law, with a seal on it; a rule of a house, with a sheet of paper on it; a habit, with nothing on it. Beside each is an empty box. Three cards: a, by-laws and 23 votes; b, Prussia, 18 August 1908; c, no example in Japan.")
def check(c):
    page(c, FULL, 1.55)
    for k, (sign, letter, words) in enumerate((("a law", "a", "by-laws, 23 votes"), ("a rule", "b", "Prussia, 18 August 1908"), ("a habit", "c", "no example in Japan"))):
        x = 2.25 + 4.45 * k
        box(c, x - 2.1, 3.3, x + 2.1, 3.85, SOURCE, "white")
        say(c, x, 3.57, bold(letter) + "  " + words)
        door(c, x - 0.4, 0.15, 1.15, 2.1, sign=sign)
        if k == 0:
            c.circle((x - 0.4, 1.65), 0.2, color="#991B1B", fill="#DC2626", width=1.2)
        if k == 1:
            c.polygon([(x - 0.68, 1.35), (x - 0.12, 1.35), (x - 0.12, 2.0), (x - 0.68, 2.0)], color=GREY, fill="white", width=0.9)
            for j in range(3):
                c.segment((x - 0.58, 1.87 - 0.17 * j), (x - 0.22, 1.87 - 0.17 * j), color=GREY, width=0.8)
        box(c, x + 0.5, 0.45, x + 1.2, 1.15, GREY, "white", 1.1, "dashed")
