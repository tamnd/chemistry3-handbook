"""F6, Chapter 11, fig:irb-masurium. The two claims of 1925 step by step: rhenium and masurium."""

from _f6_11 import FULL, GREY, INK, SLIP, SOURCE, bold, box, figure, page, say, tint

STEPS = (("lines on their plate, 1925", 1, 1), ("seen again by others", 1, 0), ("an amount to weigh, 1928", 1, 0))


@figure("f6-11-masurium-claim", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A small table with two columns, place 75 rhenium and place 43 masurium, and three rows. Lines on their plate in 1925: yes for both. Seen again by others: yes for rhenium, no for masurium. An amount to weigh in 1928: yes for rhenium, no for masurium.")
def claim(c):
    page(c, FULL, 1.75)
    say(c, 7.4, 4.05, bold("75, rhenium"), size="small")
    say(c, 11.4, 4.05, bold("43, masurium"), size="small")
    for k, (words, a, b) in enumerate(STEPS):
        y = 3.1 - 1.15 * k
        c.segment((0.1, y + 0.57), (13.36, y + 0.57), color="#D1D5DB", width=0.7)
        say(c, 0.2, y, words, pos="right")
        for x, yes in ((7.4, a), (11.4, b)):
            col = SOURCE if yes else SLIP
            box(c, x - 1.2, y - 0.38, x + 1.2, y + 0.38, col, tint(col, 0.88), 1.0)
            say(c, x, y, bold("yes") if yes else bold("no"), color=col)
