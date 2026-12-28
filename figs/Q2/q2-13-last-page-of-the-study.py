"""Q2, Chapter 13, fig:aga-last-page. The first sheet that a reader of a study sees, as an empty form."""
from _q2_13 import BAD, FORCE, FULL, GOOD, HYBRID, INK, figure, file, lines, page

ROWS = (("Question", INK, "What did you want to know, in one sentence?"), ("Answer", GOOD, "Which numbers, with which unit, for which temperature?"), ("Bar", HYBRID, "How far off may they be, and which errors are in the bar?"),
        ("Methods", HYBRID, "Functional, basis, correction, program with its version"), ("Files", FORCE, "Where is the folder, and what is the one command?"), ("Open", BAD, "What is missing, and which sentence hangs on it?"),
        ("Not said", BAD, "What could a reader think that the study does not show?"))


@figure("q2-13-last-page-of-the-study", size=(FULL, 2.9), kind="drawing",
        alt="A sheet with seven lines, each with a question in grey and an empty line to write on. Question: what did you want to know? Answer: which numbers, unit and temperature? Bar: how far off, and which errors are in it? Methods: functional, basis, correction, program with version. Files: where is the folder, and what is the one command? Open: what is missing, and which sentence hangs on it? Not said: what could a reader think that the study does not show?")
def chart(c):
    page(c, FULL, 2.9)
    file(c, 0.1, 0.1, 13.35, 7.25, color=INK)
    for k, (head, col, words) in enumerate(ROWS):
        y = 6.75 - 0.98 * k
        lines(c, 0.4, y, head, pos="right", color=col, size="footnotesize")
        lines(c, 2.35, y, words, pos="right", color="muted", size="footnotesize")
        c.segment((2.35, y - 0.55), (12.9, y - 0.55), color="light", width=0.8, dash="dotted")
