"""F6, Chapter 1, fig:fcm-wash. Grade and recovery after each washing: each round keeps 99 percent of the malachite and 43 percent of the stone.

This is the still picture. The moving one is interactive/fcm-wash-the-ore."""

from _f6_01 import FULL, GREEN, GREY, SLIP, STONE, figure, page, say, tint

from chb.figlib import physics as ph

GOOD = [50 * 0.99 ** n for n in range(7)]
REST = [950 * 0.43 ** n for n in range(7)]
GRADE = [g / (g + s) for g, s in zip(GOOD, REST, strict=True)]
RECOVERY = [g / 50 for g in GOOD]
assert [round(v, 2) for v in GRADE] == [0.05, 0.11, 0.22, 0.39, 0.60, 0.77, 0.89] and 80 < GOOD[4] + REST[4] < 81
TEAL = "#0F6868"


@figure("f6-01-wash-the-ore", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Left: the grade goes up from 0.05 to 0.89 in six washings, and the recovery goes down slowly from 1 to 0.94. Right: the mass as a square, 1000 grams "
            "before the washing and 80.5 grams after four rounds. The green part has nearly the same size in both.")
def wash(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 6), (0, 1), box=(0.95, 1.0, 7.6, 6.1))
    f.axes("", "", xticks=range(7), yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], over=0.2)
    for ys, colour, square in ((RECOVERY, SLIP, True), (GRADE, TEAL, False)):
        f.curve((range(7), ys), color=colour, width=1.6)
        for n, v in enumerate(ys):
            x, y = f(n, v)
            if square:
                c.polygon([(x - 0.09, y - 0.09), (x + 0.09, y - 0.09), (x + 0.09, y + 0.09), (x - 0.09, y + 0.09)], color=colour, fill="white", width=1.3)
            else:
                c.circle((x, y), 0.1, color=colour, fill=colour, width=0.5)
    say(c, 1.5, 5.45, "recovery", pos="right", color=SLIP)
    say(c, 4.75, 3.3, "grade", pos="right", color=TEAL)
    say(c, 4.3, 0.25, "number of washings")
    side = lambda m: 3.3 * (m / 1000) ** 0.5
    for x, n, words in ((8.6, 0, "1000 g"), (12.3, 4, "80.5 g")):
        total = GOOD[n] + REST[n]
        s, g = side(total), GOOD[n] / total
        c.polygon([(x, 1.6), (x + s, 1.6), (x + s, 1.6 + s), (x, 1.6 + s)], color=GREY, fill=tint(STONE, 0.4), width=0.8)
        c.polygon([(x, 1.6), (x + s, 1.6), (x + s, 1.6 + s * g), (x, 1.6 + s * g)], color=GREEN, fill=tint(GREEN, 0.2), width=0.8)
        say(c, x + s / 2, 1.2, words)
        say(c, x + s / 2, 0.78, "before" if n == 0 else "after 4", color=GREY)
    say(c, 8.6, 5.75, "green: malachite", pos="right", color=GREEN)
    say(c, 8.6, 5.3, "grey: stone", pos="right", color=GREY)
