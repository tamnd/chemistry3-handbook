"""F2, Chapter 12, fig:nbk-nine-questions. The first page with the questions of a stranger."""

from _f2_12 import POOR, QUESTIONS, hand, head, number, page, said

from chb.figlib import FULL, figure

HIGH = 5.6


@figure("f2-12-nine-questions", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="The page with seven lines on the left, and on the right a person who asks nine questions. " + " ".join(f"{i + 1}, at the line {POOR[n]}: {q}" for i, (n, q, _) in enumerate(QUESTIONS)))
def nine_questions(c):
    c.view(0, 13.46, 0, HIGH)
    line = page(c, 0.1, 0.1, 5.9, HIGH - 0.05, step=0.68, first=0.55)
    for i, s in enumerate(POOR):
        hand(c, 0.4, line(i), s, size="small")
    seen, all_of = {}, [n for n, _, _ in QUESTIONS]
    for i, (n, q, _) in enumerate(QUESTIONS):
        k = seen.get(n, 0)
        seen[n] = k + 1
        number(c, (5.55 - 0.45 * (all_of.count(n) - 1 - k), line(n)), i + 1)
        y = HIGH - 0.42 - 0.585 * i
        number(c, (6.9, y), i + 1)
        said(c, 7.25, y, q, size="small")
    head(c, 12.5, 2.3, r=0.55)
