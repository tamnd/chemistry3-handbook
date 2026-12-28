"""Q2, Chapter 7, fig:cnf-summary. The four steps of the chapter. A drawing; the numbers in it are those of the text."""
from _q2_07 import EXACT, FIELD, FULL, GREY, HYBRID, XTB, arrow, figure, page, rect, words

STEPS = (("Count", ("$3^n$ choices,", "fewer shapes"), GREY), ("Search", ("by rule or", "by chance"), FIELD), ("Sort", ("cheap method,", "then a good one"), XTB), ("Weigh", ("copies and", "Gibbs energy"), HYBRID))


@figure("q2-07-summary-funnel", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Four boxes in a row, joined by arrows. Count: three to the power n choices, fewer shapes. Search: by rule or by chance. Sort: a cheap method, then a good one. Weigh: copies and Gibbs energy. An arrow from the last box leads to the words: a mean that you can compare with a measurement.")
def steps(c):
    page(c, FULL, 1.9)
    w, gap = 2.85, 0.6
    for k, (head, say, col) in enumerate(STEPS):
        x = 0.15 + k * (w + gap)
        rect(c, x, 1.75, x + w, 4.6, color=col, fill=col, k=0.88, width=1.2)
        words(c, x + w / 2, 4.05, head, color=col)
        for j, s in enumerate(say):
            words(c, x + w / 2, 3.2 - 0.55 * j, s)
        if k < 3:
            arrow(c, (x + w + 0.08, 3.2), (x + w + gap - 0.08, 3.2), color=GREY, width=1.6)
    x = 0.15 + 3 * (w + gap) + w / 2
    arrow(c, (x, 1.7), (x, 1.0), color=EXACT, width=1.4)
    words(c, 13.1, 0.6, "a mean that you can compare with a measurement", pos="left", gap=0, color=EXACT)
