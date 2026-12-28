"""Q2, Chapter 13, fig:aga-plan-again. The plan of Chapter 1 with marks for what was done, what was changed and what is open."""
from _q2_13 import FORCE, FULL, HYBRID, INK, figure, file, lines, page, sign

DONE, CHANGED, OPEN = ("+", HYBRID), ("!", FORCE), ("?", "muted")
PLAN = (("question", "Which shape in the gas? And in water?", "as planned", DONE), ("difference", "shapes; neutral against two charges", "as planned", DONE), ("model", "gas at 0 K; then smooth water", "298 K as well", CHANGED),
        ("method", "B3LYP-D4, and one better method", "runs not ended", OPEN), ("allowed error", "1 to 2 kJ/mol", "not known yet", OPEN), ("test", "constants of turning of two shapes", "tests shapes, not energies", CHANGED), ("end", "two good methods disagree: no winner", "not reached yet", OPEN))


@figure("q2-13-alanine-plan-again", size=(FULL, 2.7), kind="drawing",
        alt="The plan of Chapter 1 with seven lines and a mark beside each. As planned: question and difference. Changed: the model, now at 298 K as well, and the test, which tests shapes and not energies. Open: the method, whose runs have not ended; the allowed error, not known yet; the end, not reached yet.")
def chart(c):
    page(c, FULL, 2.7)
    file(c, 0.1, 0.1, 13.35, 6.75, color=INK)
    for k, (head, words, mark, (letter, col)) in enumerate(PLAN):
        y = 6.2 - 0.9 * k
        if k:
            c.segment((0.3, y + 0.45), (13.1, y + 0.45), color="light", width=0.7)
        lines(c, 0.35, y, head, pos="right", color="muted", size="footnotesize")
        lines(c, 2.5, y, words, pos="right", size="footnotesize")
        sign(c, 9.2, y, letter, color=col, r=0.18)
        lines(c, 9.55, y, mark, pos="right", color=col, size="footnotesize")
