"""Q2, Chapter 13, fig:aga-way. From the input to the sentence, with one slow arrow and three fast ones."""
from _q2_13 import BAD, FORCE, FULL, GOOD, HYBRID, card, figure, file, lines, page, tint, tt


@figure("q2-13-which-way-to-the-number", size=(FULL, 2.3), kind="drawing",
        alt="Five sheets in a row, joined by arrows: input, raw output, table, figure, sentence. The arrow from the input to the raw output is thick and marked: hours or days, happens once. The three other arrows are thin and marked: a second each, by a program. A hand with a pencil on the raw output is crossed out.")
def chart(c):
    page(c, FULL, 2.3)
    spots = ((0.2, "input", ("model", "seeds"), HYBRID), (4.05, "raw output", ("as the pro-", "gram wrote it"), FORCE), (6.95, "table", ("208.2", "208.8"), GOOD), (9.35, "figure", ("", ""), GOOD), (11.75, "sentence", ("The box", "had 207 K."), GOOD))
    for x, name, words, col in spots:
        w = 2.05 if name == "raw output" else 1.6
        file(c, x, 2.5, x + w, 4.6, color=col, fill=tint(col, 0.93))
        lines(c, x + w / 2, 2.1, name, color=col)
        if name != "figure":
            lines(c, x + w / 2, 3.65, *words, step=0.5, size="footnotesize")
    c.path([(9.6, 4.1), (9.6, 2.8), (10.75, 2.8)], color="muted", width=0.9)
    for k, h in enumerate((0.8, 0.83, 0.6)):
        c.point((9.85 + 0.32 * k, 2.8 + h), color=GOOD, r=1.8)
    c.arrow((1.95, 3.5), (3.95, 3.5), color=BAD, width=3.0)
    lines(c, 2.95, 5.35, "hours or days,", "happens once", color=BAD, size="footnotesize")
    for x in (6.15, 8.6, 11.0):
        c.arrow((x + 0.03, 3.5), (x + 0.7, 3.5), color=GOOD, width=1.2)
    lines(c, 9.8, 5.35, "a second each,", "made by a program", color=GOOD, size="footnotesize")
    card(c, 1.7, 0.2, 11.76, 1.3, color=FORCE, fill=tint(FORCE, 0.93))
    lines(c, 6.7, 0.75, "Nobody edits the raw output, and all to the right can be made again.", size="footnotesize")
