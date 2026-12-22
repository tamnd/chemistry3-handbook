"""F2, Chapter 12, fig:nbk-page-builder. Three states of a page while its fields are filled in, and the questions that are still open."""

from _f2_12 import ASK, FIELDS, OK, PAPER, RULE, open_questions, said

from chb.figlib import FULL, figure, tint

STATES = [1, 5, 8]
KEYS = [k for k, _, _ in FIELDS]
COUNTS = [len(open_questions(KEYS[:n])) for n in range(9)]
assert COUNTS == [9, 8, 8, 8, 8, 4, 3, 1, 1]
HIGH = 5.5


@figure("f2-12-page-builder", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Three pages with eight fields each. In the first only the date is filled in, and 8 questions are open. In the second also aim, plan, risk and what I did, and 4 are open. "
            "In the third all eight fields are filled in, and 1 is open: how long did you stir?")
def page_builder(c):
    c.view(0, 13.46, 0, HIGH)
    for j, n in enumerate(STATES):
        x0 = 0.05 + 4.55 * j
        for i, (_, name, _) in enumerate(FIELDS):
            y = HIGH - 0.05 - 0.5 * (i + 1)
            c.polygon([(x0, y), (x0 + 4.2, y), (x0 + 4.2, y + 0.5), (x0, y + 0.5)], fill=PAPER if i < n else "white", color="muted", width=0.6)
            said(c, x0 + 0.15, y + 0.25, name, color=OK if i < n else "mutedtext")
            if i < n:
                c.segment((x0 + 2.3, y + 0.31), (x0 + 4.0, y + 0.31), color="#1F3F77", width=1.1)
                c.segment((x0 + 2.3, y + 0.17), (x0 + 3.5, y + 0.17), color="#1F3F77", width=1.1)
        for q in range(9):
            c.circle((x0 + 0.27 + 0.455 * q, 1.0), 0.16, fill=ASK if q < COUNTS[n] else "white", color=ASK if q < COUNTS[n] else RULE, width=0.9)
        c.text((x0 + 2.1, 0.42), r"\strut\textbf{" + str(COUNTS[n]) + "} " + ("question" if COUNTS[n] == 1 else "questions") + " open", gap=0, size="small")
