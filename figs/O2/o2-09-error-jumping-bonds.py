"""O2, Chapter 9, fig:bnz-error-jump. The wrong arrow and the right one between the two drawings of benzene."""

from _o2_09 import RIGHT, WRONG, both, cross, hook, page, panel, resonance, sticks, words

from chb.figlib import FULL, figure

H = 1.85


@figure("o2-09-error-jumping-bonds", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, the two drawings of benzene with two half arrows between them, struck out in red: two molecules. Right, the same drawings with one arrow that has two heads, and a green hook: "
            "one molecule.")
def jump(c):
    page(c, FULL, H)
    y = 2.6
    for x, colour, text in ((0.1, WRONG, "two molecules"), (6.85, RIGHT, "one molecule")):
        panel(c, x, 0.75, x + 6.5, 4.5, colour, 0.95)
        sticks(c, x + 1.4, y, 6, (0, 2, 4), bondlength=1.0, width=1.4)
        sticks(c, x + 5.1, y, 6, (1, 3, 5), bondlength=1.0, width=1.4)
        words(c, x + 3.25, 0.35, text, colour)
        if colour == WRONG:
            both(c, (x + 2.75, y), 1.0, width=1.1)
            cross(c, x + 3.25, y, 0.42, width=2.4)
        else:
            resonance(c, x + 2.75, y, 1.0, width=1.5)
            hook(c, x + 3.25, y + 0.75, 0.28)
