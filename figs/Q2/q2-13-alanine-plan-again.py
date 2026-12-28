"""Q2, Chapter 13, fig:aga-plan-again. The plan of Chapter 1 with marks for what was done and what was changed."""
from _q2_13 import FORCE, FULL, HYBRID, INK, figure, file, lines, page, sign

PLAN = (("question", "Which shape in the gas? And in water?", "as planned", 0), ("difference", "shapes; neutral against two charges", "as planned", 0), ("model", "gas at 0 K; then smooth water", "298 K as well", 1),
        ("method", "B3LYP-D4, and one better method", "as planned", 0), ("allowed error", "1 to 2 kJ/mol", "asked for, not reached", 1), ("test", "constants of turning of two shapes", "tests shapes, not energies", 1), ("end", "two good methods disagree: no winner", "used for the shares", 0))


@figure("q2-13-alanine-plan-again", size=(FULL, 2.7), kind="drawing",
        alt="The plan of Chapter 1 with seven lines and a mark beside each. As planned: question, difference, method, and the rule for the end, which was used for the shares. Changed: the model, now at 298 K as well; the allowed error of 1 to 2 kJ/mol, asked for and not reached; the test, which tests shapes and not energies.")
def chart(c):
    page(c, FULL, 2.7)
    file(c, 0.1, 0.1, 13.35, 6.75, color=INK)
    for k, (head, words, mark, changed) in enumerate(PLAN):
        y = 6.2 - 0.9 * k
        col = FORCE if changed else HYBRID
        if k:
            c.segment((0.3, y + 0.45), (13.1, y + 0.45), color="light", width=0.7)
        lines(c, 0.35, y, head, pos="right", color="muted", size="footnotesize")
        lines(c, 2.5, y, words, pos="right", size="footnotesize")
        sign(c, 9.2, y, "!" if changed else "+", color=col, r=0.18)
        lines(c, 9.55, y, mark, pos="right", color=col, size="footnotesize")
