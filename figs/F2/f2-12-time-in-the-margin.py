"""F2, Chapter 12, fig:nbk-times. A page with times, and how long each step took."""

from _f2_12 import ASK, OK, hand, page, said, title

from chb.figlib import FULL, figure, tint

HIGH = 4.9
LINES = [("10:02", "50 mL of water in, stirred"), ("10:08", "all of it, sand too, onto the filter"), ("10:43", "run through at last"), ("10:45", "first rinse, 15 mL"), ("11:12", "run through"),
         ("11:14", "second rinse, 15 mL"), ("11:39", "run through")]
MIN = [int(t[:2]) * 60 + int(t[3:]) for t, _ in LINES]
TOOK = [b - a for a, b in zip(MIN, MIN[1:], strict=False)]
WAIT = [TOOK[1], TOOK[3], TOOK[5]]
assert TOOK == [6, 35, 2, 27, 2, 25] and sum(TOOK) == 97 and sum(WAIT) == 87


@figure("f2-12-time-in-the-margin", size=(FULL, HIGH / 2.54), kind="graph",
        alt="A page with seven lines, each with its time: " + "; ".join(f"{t} {s}" for t, s in LINES) + ". Beside it bars for the minutes between the lines: " + ", ".join(map(str, TOOK))
            + ". The three long bars are the times when the water ran through the paper.")
def times(c):
    c.view(0, 13.46, 0, HIGH)
    line = page(c, 0.1, 0.1, 7.3, HIGH - 0.05, step=0.6, first=0.75, margin=1.35)
    for i, (t, s) in enumerate(LINES):
        hand(c, 0.3, line(i), t)
        hand(c, 1.55, line(i), s)
    title(c, 7.75, HIGH - 0.3, "minutes to the next line", pos="right")
    for i, d in enumerate(TOOK):
        y, wait = line(i + 0.5), i in (1, 3, 5)
        c.polygon([(7.75, y - 0.16), (7.75 + 0.13 * d, y - 0.16), (7.75 + 0.13 * d, y + 0.16), (7.75, y + 0.16)], fill=tint(ASK if wait else OK, 0.35), color=ASK if wait else OK, width=0.7)
        said(c, 7.9 + 0.13 * d, y, str(d), color=ASK if wait else OK)
