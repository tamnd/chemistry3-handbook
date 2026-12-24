"""F6, Chapter 5, fig:tpo-check-first. Four sentences with the word first, for the check of the section."""

from _f6_05 import FULL, GREY, SOURCE, card, figure, page, say, tint


@figure("f6-05-check-first", size=(FULL, 1.8), aspect="auto", kind="drawing",
        alt="Four numbered cards. 1: Scheele discovered oxygen first. 2: Priestley was the first to discover oxygen. 3: Lavoisier "
            "discovered oxygen. 4: Three people discovered oxygen at the same time.")
def check_first(c):
    page(c, FULL, 1.8)
    words = (["Scheele discovered", "oxygen first."], ["Priestley was the first", "to discover oxygen."], ["Lavoisier discovered", "oxygen."],
             ["Three people discovered", "oxygen at the same time."])
    for k, lines in enumerate(words):
        x, y = 0.1 + 6.73 * (k % 2), 2.4 - 2.25 * (k // 2)
        card(c, x, y, x + 6.53, y + 2.05, GREY, k=0.97)
        c.circle((x + 0.65, y + 1.02), 0.34, n=32, color=SOURCE, fill=tint(SOURCE, 0.85), width=1.1)
        say(c, x + 0.65, y + 1.02, str(k + 1), color=SOURCE)
        say(c, x + 1.3, y + 1.25, lines, pos="right", size="normalsize", lead=0.5)
