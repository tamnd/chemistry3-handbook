"""Q2, Chapter 13, fig:aga-one-command. The border between the runs and the command that makes all tables."""
from _q2_13 import BAD, FORCE, FULL, GOOD, HYBRID, card, figure, file, lines, page, tint, tt


@figure("q2-13-one-command", size=(FULL, 2.5), kind="drawing",
        alt="A dashed vertical line divides the page. Left of it an input goes by a thick arrow, marked hours or days, to three raw outputs. Right of it one command, a button with the words make all, leads from the raw outputs to a table, a figure and a line for the text, marked one second.")
def chart(c):
    page(c, FULL, 2.5)
    c.segment((6.45, 0.2), (6.45, 6.2), color=BAD, width=1.4, dash="dashed")
    lines(c, 3.1, 5.9, "the run, hours or days", color=FORCE)
    lines(c, 10.0, 5.9, "the command, one second", color=GOOD)
    file(c, 0.3, 2.1, 2.0, 4.3, color=HYBRID, fill=tint(HYBRID, 0.92))
    lines(c, 1.15, 3.1, "input")
    c.arrow((2.15, 3.2), (3.75, 3.2), color=FORCE, width=3.0)
    for k in (2, 1, 0):
        file(c, 3.95 + 0.2 * k, 1.9 + 0.25 * k, 5.75 + 0.2 * k, 4.1 + 0.25 * k, color=FORCE, fill=tint(FORCE, 0.93))
    lines(c, 4.85, 3.1, "raw", "outputs", step=0.5)
    c.arrow((6.6, 3.2), (7.2, 3.2), color=GOOD, width=1.6)
    card(c, 7.3, 2.55, 9.3, 3.85, color=GOOD, fill=GOOD)
    lines(c, 8.3, 3.2, tt("make all"), color="white")
    for y, words in ((4.7, "tables"), (3.2, "figures"), (1.7, "numbers in the text")):
        c.arrow((9.4, 3.2), (10.1, y), color=GOOD, width=1.4)
        card(c, 10.2, y - 0.5, 13.3, y + 0.5, color=GOOD, fill=tint(GOOD, 0.92))
        lines(c, 11.75, y, words)
    lines(c, 3.1, 0.7, "keep it", color="muted")
    lines(c, 10.0, 0.7, "throw it away and make it again", color="muted")
