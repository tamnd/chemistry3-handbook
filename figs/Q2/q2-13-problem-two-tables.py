"""Q2, Chapter 13, fig:aga-problem-tables. The raw energies of five invented shapes and two tables of their gaps."""
from _q2_13 import FORCE, FULL, HYBRID, INK, figure, file, lines, num, page, tint, tt

RAW = (("a", -323.41346), ("b", -323.41300), ("c", -323.41140), ("d", -323.41114), ("e", -323.40971))
PAPER, FOLDER = (0.0, 1.2, 5.4, 6.1, 9.8), (0.0, 1.2, 4.5, 1.5, 9.9)
assert [round(2625.5 * (e - RAW[0][1]), 1) for _, e in RAW] == list(PAPER)


@figure("q2-13-problem-two-tables", size=(FULL, 2.3), kind="drawing",
        alt="Three sheets. Raw output, energies in hartree: a minus 323.41346, b minus 323.41300, c minus 323.41140, d minus 323.41114, e minus 323.40971. Table of the paper, gaps in kJ/mol: 0.0, 1.2, 5.4, 6.1, 9.8. Table in the folder: 0.0, 1.2, 4.5, 1.5, 9.9.")
def chart(c):
    page(c, FULL, 2.3)
    for x0, w, head, unit, body, col in ((0.2, 4.9, "the raw output", "energy, hartree", [num(e, 5) for _, e in RAW], FORCE), (5.6, 3.6, "the paper", "gap, kJ/mol", [num(v, 1) for v in PAPER], INK),
                                         (9.6, 3.6, "the folder", "gap, kJ/mol", [num(v, 1) for v in FOLDER], HYBRID)):
        file(c, x0, 0.1, x0 + w, 5.0, color=col, fill=tint(col, 0.95))
        lines(c, x0 + w / 2, 5.4, head, color=col)
        lines(c, x0 + 0.4, 4.55, "shape", pos="right", color="muted", size="footnotesize")
        lines(c, x0 + w - 0.45, 4.55, unit, pos="left", color="muted", size="footnotesize")
        for k, v in enumerate(body):
            y = 3.85 - 0.77 * k
            lines(c, x0 + 0.65, y, RAW[k][0], pos="right")
            lines(c, x0 + w - 0.6, y, tt(v), pos="left")
