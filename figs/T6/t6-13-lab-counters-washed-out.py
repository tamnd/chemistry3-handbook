"""T6, Chapter 13, section 7. One round of the game with counters."""

from _t6 import GREY, LINE, WRONG, cross, page, rect, says, tint, words
from _t6_13 import left

from chb.figlib import BACK, FULL, MAIN, figure

H = 2.75


@figure("t6-13-lab-counters-washed-out", size=(FULL, H), kind="apparatus",
        alt="Four steps of one round on a sheet of paper. Toss: eight counters, five with the cross up. Add: five new counters from the store, so there are 13. Count: a third of 13 is 4.3, rounded up to 5. Take: five counters go back to the store, and 8 stay.")
def draw(c):
    page(c, FULL, H)
    crossed = (0, 2, 3, 5, 6)
    spots = [(0.42 + 0.62 * (k % 4), 2.75 - 0.62 * (k // 4)) for k in range(16)]
    for k, (title, lines) in enumerate((("1. toss", ["8 counters,", "5 crosses"]), ("2. add", ["one for each", "cross: 13"]), ("3. count", ["a third of 13,", "rounded up: 5"]), ("4. take", ["5 go,", "8 are left"]))):
        x0 = 0.15 + 3.33 * k
        words(c, x0 + 1.45, 6.55, title)
        rect(c, x0, 2.0, x0 + 2.95, 6.1, colour=GREY, width=1.0, fill="#ffffff", layer=BACK)
        words(c, x0 + 1.45, 1.35, lines)
        if k < 3:
            c.arrow((x0 + 2.97, 4.0), (x0 + 3.31, 4.0), color=LINE, width=1.5)
        for i in range(8 if k == 0 else 13):
            x, y = x0 + spots[i][0] + 0.1, spots[i][1] + 2.8
            gone = k in (2, 3) and i >= 8
            if k == 3 and gone:
                c.circle((x, y), 0.24, color=GREY, width=0.9, fill=None, dash="dotted")
                continue
            c.circle((x, y), 0.25, fill=tint("#B7791F", 0.45 if i < 8 else 0.8), color=WRONG if gone else LINE, width=2.0 if gone else 1.0, layer=MAIN)
            if k == 0:
                if i in crossed:
                    cross(c, x, y, r=0.1, colour=LINE, width=1.6)
            elif i >= 8:
                if k == 1:
                    words(c, x, y, "+")
    says(c, 13.35, 0.3, "drawn, a third goes in this game")
