"""F6, Chapter 14, fig:wim-two-of-43. One square for each person with a Nobel Prize in Chemistry from 1901 to 1945."""

from _f6_14 import FULL, GREY, SOFT, WOMAN, figure, laureates, page, rect, say


@figure("f6-14-two-of-43", size=(FULL, 1.3), aspect="auto", kind="graph",
        alt="43 squares in three rows, in the order of the years. Two of them are dark: number 11, Marie Curie, 1911, and number 34, Irène Joliot-Curie, 1935.")
def squares(c):
    page(c, FULL, 1.3)
    s, x0 = 0.62, 0.35
    for k, r in enumerate(laureates()):
        x, y = x0 + s * (k % 15), 2.35 - s * (k // 15)
        woman = r["gender"] == "female"
        rect(c, x, y, x + s - 0.1, y + s - 0.1, WOMAN if woman else GREY, WOMAN if woman else SOFT, 0.7)
        if woman:
            c.segment((x0 + s * (15 if k < 15 else 13), y + 0.26), (10.0, y + 0.26), color=WOMAN, width=1.0)
            say(c, 10.1, y + 0.26, r["prize_year"] + " " + r["name"], pos="right", color=WOMAN)
    say(c, x0, 0.55, "one square for each person, in the order of the years", pos="right", color=GREY)
