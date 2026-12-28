"""T6, Chapter 10, section 1. People at a wide gate and at a narrow gate."""

# names
from _t6 import A, GREY, LINE, TANK, page, rect, says, tint, words
from _t6_10 import person

from chb.figlib import BACK, FULL, figure
# end

H = 3.1


@figure("t6-10-two-gates", size=(FULL, H), kind="drawing",
        alt="A crowd seen from above goes from left to right through a wide gate, a corridor and a narrow gate. In front of the narrow gate stands a dense queue. In front of the wide gate and behind the narrow gate there are few people.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.4, 1.7, 12.9, 6.3, colour=GREY, width=0.8, fill=tint(GREY, 0.95), layer=BACK)
    for x, half in ((4.2, 1.05), (9.3, 0.36)):
        for a, b in ((1.7, 4.0 - half), (4.0 + half, 6.3)):
            rect(c, x - 0.11, a, x + 0.11, b, colour=LINE, width=1.0, fill=tint(LINE, 0.35))
    for x, y in ((1.0, 5.2), (1.4, 2.9), (2.1, 4.2), (2.6, 5.5), (3.0, 3.1), (3.5, 4.4), (4.2, 3.5), (4.2, 4.6), (5.0, 5.3), (5.2, 2.6), (5.9, 4.1)):
        person(c, x, y, TANK)
    for k in range(6):
        for j in range(5 if k % 2 else 6):
            person(c, 8.75 - 0.42 * k, 4.0 + (j - (4 if k % 2 else 5) / 2) * (0.56 - 0.02 * k), A)
    for x, y in ((9.3, 4.0), (10.3, 4.3), (11.3, 3.6), (12.3, 4.5)):
        person(c, x, y, TANK)
    c.arrow((10.0, 5.6), (12.4, 5.6), width=1.6)
    words(c, 4.2, 6.75, ["wide gate: 60 a minute"])
    words(c, 9.3, 6.75, ["narrow gate: 20 a minute"])
    words(c, 2.2, 1.2, "20 a minute come through")
    words(c, 7.6, 1.2, "the queue", colour=A)
    words(c, 11.3, 1.2, "20 a minute get out")
    says(c, 13.35, 0.4, "drawn from above")
