"""F6, Chapter 7, fig:krl-check-odd. Two lines on arsenic, and one empty field."""

from _f6_07 import GREY, SOURCE, box, figure, page, say


@figure("f6-07-check-odd-one", size=(4.5, 1.6), aspect="auto", kind="drawing",
        alt="A small table. Vapour of arsenic: one molecule 300. Arsenic chloride: one molecule 181.5, of it 75 arsenic. Last line: atoms "
            "in one molecule of the vapour, and an empty dashed field.")
def check_odd_one(c):
    page(c, 4.5, 1.6)
    assert 75 + 3 * 35.5 == 181.5
    box(c, 0.05, 0.05, 11.35, 4.0, "white", GREY, 1.1)
    say(c, 6.9, 3.6, "one molecule", color=GREY)
    say(c, 9.8, 3.6, "arsenic in it", color=GREY)
    for y, name, a, b in ((2.85, "vapour of arsenic", "300", "300"), (2.05, "arsenic(III) chloride", "181.5", "75")):
        c.segment((0.05, y + 0.4), (11.35, y + 0.4), color=GREY, width=0.6)
        say(c, 0.35, y, name, pos="right", size="normalsize")
        say(c, 6.9, y, a, size="normalsize", color=SOURCE)
        say(c, 9.8, y, b, size="normalsize", color=SOURCE)
    c.segment((0.05, 1.55), (11.35, 1.55), color=GREY, width=1.1)
    say(c, 0.35, 0.8, "atoms in one molecule of the vapour", pos="right", size="normalsize")
    c.path([(9.0, 0.4), (10.6, 0.4), (10.6, 1.2), (9.0, 1.2)], closed=True, color=GREY, width=1.2, dash="dashed")
