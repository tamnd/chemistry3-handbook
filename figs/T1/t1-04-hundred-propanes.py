"""T1, Chapter 4, Section 3. fig:rxb-hundred-propanes. A dot for each molecule of propane that went in."""

from _t1 import GREY, page, tint, words
from _t1_04 import GREEN, react

from chb.figlib import FULL, figure

H = 2.9
OUT = react({"C3H8": 100}, (36, {"C3H8": -1, "C3H6": 1, "H2": 1}), (4, {"C3H8": -1, "C2H4": 1, "CH4": 1}))
assert (OUT["C3H8"], OUT["C3H6"], OUT["C2H4"]) == (60, 36, 4)
BAD = "#8F5B00"


@figure("t1-04-hundred-propanes", size=(FULL, H), kind="drawing",
        alt="Five rows of twenty marks. The first eight columns are the forty that reacted: thirty-six full green dots, which became propene, and four brown squares, which became something else. The other twelve columns are sixty open circles, which came out unchanged. Braces below count forty and sixty.")
def way(c):
    page(c, FULL, H)
    x0, y0, d = 0.75, 2.15, 0.62
    n = 0
    for col in range(20):
        for row in range(5):
            x, y = x0 + d * col + (0.35 if col > 7 else 0), y0 + d * (4 - row)
            if n < 36:
                c.circle((x, y), 0.22, color=GREEN, width=0.9, fill=tint(GREEN, 0.25))
            elif n < 40:
                c.path([(x - 0.2, y - 0.2), (x + 0.2, y - 0.2), (x + 0.2, y + 0.2), (x - 0.2, y + 0.2)], closed=True, color=BAD, width=0.9,
                       fill=tint(BAD, 0.3))
            else:
                c.circle((x, y), 0.22, color=GREY, width=0.9, fill="white")
            n += 1
    assert n == 100
    left, right = x0 - 0.25, x0 + 7 * d + 0.25
    c.brace((right, 1.75), (left, 1.75))
    c.brace((x0 + 19 * d + 0.6, 1.75), (right + 0.45, 1.75))
    words(c, (left + right) / 2, 1.0, "40 reacted")
    words(c, x0 + 13.5 * d + 0.35, 1.0, "60 came out unchanged")
    words(c, left, 5.35, "36 became propene", pos="right", colour=GREEN)
    words(c, right - 0.75, 5.35, "4 became something else", pos="right", colour=BAD)
