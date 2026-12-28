"""Q2, Chapter 12, fig:err-summary. One sentence with five parts."""
from _q2_12 import BAD, FORCE, FULL, GOOD, HYBRID, INK, STRUT, WAVE, box, figure, lines, page, tint


@figure("q2-12-summary-error-sentence", size=(FULL, 3.1), kind="drawing",
        alt="One sentence in five boxes under each other, and beside each box the question it answers: how much; what does the plus or minus mean; which method; from which list; where does it end.")
def chart(c):
    page(c, FULL, 3.1)
    parts = (("$-20.2 \\pm 1.1$ kJ/mol at 298 K,", "How much?", HYBRID), ("in 95 of 100 cases,", "What does ± mean?", GOOD), ("with a force field and moving water,", "Which method?", FORCE),
             ("from the errors of 14 other alcohols,", "From which list?", INK), ("and nothing about other kinds.", "Where does it end?", BAD))
    for i, (words, ask, col) in enumerate(parts):
        y = 6.35 - 1.5 * i
        box(c, 0.1, y, 8.4, y + 1.25, words, color=col)
        c.segment((8.45, y + 0.62), (9.0, y + 0.62), color=col, width=1.4)
        c.text((9.1, y + 0.62), STRUT + ask, pos="right", gap=0, color=col)
