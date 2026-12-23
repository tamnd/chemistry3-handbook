"""P4, How to use this book, fig:p4-six-questions. The six questions of Section 15.5 with the chapters that teach each one."""

from _p4_00 import FORMED, FORWARD, HIDDEN, STRUT, USED, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("What do I see, and of what is it the amount?", (1,), USED),
        ("How does it fall, over most of its way?", (2, 3), USED),
        ("What does each partner do, if I change only this one?", (2, 10, 11, 12), USED),
        ("Which lists of steps give this law?", (4, 6, 10, 14), HIDDEN),
        ("What else must the list pass?", (5, 7, 8, 9, 13), FORMED),
        ("In which run do the lists that are left differ most?", (15,), FORWARD)]
assert {n for _, chapters, _ in ROWS for n in chapters} == set(range(1, 16))
H, STEP = 0.68, 0.72


@figure("p4-00-six-questions", size=(FULL, 1.95), aspect="auto", kind="map",
        alt="A table with six questions and the chapters that teach each one. 1: What do I see, and of what is it the amount? Chapter 1. 2: How does it fall, over most of its way? Chapters 2 and 3. 3: What does each partner do, if I change "
            "only this one? Chapters 2, 10, 11 and 12. 4: Which lists of steps give this law? Chapters 4, 6, 10 and 14. 5: What else must the list pass? Chapters 5, 7, 8, 9 and 13. 6: In which run do the lists that are left differ most? Chapter 15.")
def six(c):
    page(c, FULL, 1.95)
    c.text((1.25, 4.62), STRUT + "ask this", pos="right", size="small", color="muted", gap=0)
    c.text((9.75, 4.62), STRUT + "and learn it in Chapter", pos="right", size="small", color="muted", gap=0)
    for k, (words, chapters, ink) in enumerate(ROWS):
        y = 3.98 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(ink, 0.93), color=None)
        c.circle((0.65, y), 0.24, fill=ink, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        c.text((1.25, y), STRUT + words, pos="right", gap=0)
        for i, n in enumerate(chapters):
            x = 10.05 + i * STEP
            c.circle((x, y), 0.26, fill="white", color=ink, width=1.1)
            c.text((x, y), str(n), size="small", color=ink, gap=0)
