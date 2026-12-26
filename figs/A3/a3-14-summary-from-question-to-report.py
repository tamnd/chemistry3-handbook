"""A3, Chapter 14: summary from question to report."""

from _a3_14 import GREY, INK, RIGHT, WRONG, lines, page, rect, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-summary-from-question-to-report", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A road goes from a wish at the left through five gates to a report at the right. Along the road stand fourteen doors "
            "with the numbers of the instruments. Under the gates the numbers of the doors that are closed for the tea are written. "
            "One door, number 11, is open.")
def summary_from_question_to_report(c):
    page(c, FULL, 2.7)
    c.polygon([(0.2, 3.0), (13.2, 3.0), (13.2, 3.75), (0.2, 3.75)], fill=tint("#A16207", 0.82), color=None, layer=0)
    c.arrow((0.4, 3.37), (13.1, 3.37), color="#A16207", width=1.2)
    shut = ((1, 4, 5, 6, 13, 14), (7,), (), (2, 3, 8), (9, 10, 12))
    gate = {n: k for k, out in enumerate(shut) for n in out}
    for n in range(1, 15):
        x = 0.35 + 0.92 * (n - 1)
        free = n not in gate
        rect(c, x, 4.35, x + 0.72, 5.75, tint(RIGHT, 0.6) if free else tint(GREY, 0.75), RIGHT if free else GREY, 1.8 if free else 0.9)
        words(c, x + 0.36, 5.05, str(n), RIGHT if free else "mutedtext")
        if not free:
            c.segment((x + 0.05, 4.4), (x + 0.67, 5.7), color=WRONG, width=0.9, layer=4)
    words(c, 9.91, 6.2, "open", RIGHT)
    words(c, 0.35, 6.2, "fourteen doors, for the tea", pos="right")
    words(c, 0.2, 2.45, "a wish", pos="right")
    words(c, 13.2, 2.45, "a report", pos="left")
    for k, (rows, out) in enumerate(((["atoms or", "molecules?"], "6"), (["does it", "fit in?"], "1"), (["used", "up?"], "0"), (["sees it?"], "3"), (["how sure,", "what price?"], "3"))):
        x = 2.7 + 2.05 * k
        c.segment((x, 2.75), (x, 4.0), color=INK, width=2.2)
        lines(c, x, 2.3, rows)
        words(c, x, 1.3, f"closes {out}", WRONG)
    words(c, 6.7, 0.55, "error, matrix and number of samples come before the limit")
