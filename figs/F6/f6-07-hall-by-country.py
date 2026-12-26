"""F6, Chapter 7, fig:krl-hall-by-country. The 126 names of the list by country, one dot for one name."""

from _f6_07 import FULL, GREY, SOURCE, figure, page, say, tint


LIST = (("German states", 56), ("France", 21), ("England", 17), ("Austria", 7), ("Russia", 7), ("Switzerland", 6), ("Sweden", 4), ("Belgium", 3), ("Italy", 2),
        ("Mexico", 1), ("Portugal", 1), ("Spain", 1))
assert sum(n for _, n in LIST) == 126


@figure("f6-07-hall-by-country", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Rows of dots, one dot for one person. " + ", ".join(f"{a} {n}" for a, n in LIST) + ".")
def hall_by_country(c):
    page(c, FULL, 3.1)
    for k, (name, n) in enumerate(LIST):
        y = 7.45 - 0.62 * k
        say(c, 2.6, y, name, pos="left")
        for q in range(n):
            c.circle((2.95 + 0.168 * q, y), 0.075, n=20, color=SOURCE, fill=tint(SOURCE, 0.35), width=0.6)
        say(c, 2.95 + 0.168 * n + 0.1, y, str(n), pos="right", color=SOURCE)
        if k % 2 == 0:
            c.segment((0.05, y - 0.31), (13.4, y - 0.31), color=tint(GREY, 0.8), width=0.4)
    say(c, 13.35, 0.35, "one dot is one name, 126 together", pos="left", color=GREY)
