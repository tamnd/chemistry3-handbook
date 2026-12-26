"""M1, Chapter 14: a triangle with the number 1 and three questions that it leaves open."""

from _m1_14 import ONE, RADICAL, TWO, arrow, page, panel, words

from chb.figlib import FULL, figure

H = 2.0


@figure("m1-14-what-a-code-does-not-say", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left a triangle of three arrows with the number 1, and below it: the chain is PET. On the right three questions in "
             "boxes: What else is in it? How long are the chains now? Which way will it go, and is there a plant here?")
def code(c):
    page(c, FULL, H)
    p = [(2.0, 4.45), (3.35, 2.1), (0.65, 2.1)]
    for k in range(3):
        a, b = p[k], p[(k + 1) % 3]
        u = (b[0] - a[0], b[1] - a[1])
        arrow(c, (a[0] + 0.1 * u[0], a[1] + 0.1 * u[1]), (a[0] + 0.9 * u[0], a[1] + 0.9 * u[1]), "ink", 2.4)
    c.text((2.0, 2.85), "\\Large\\textbf{1}", color="ink", gap=0)
    words(c, 2.0, 1.5, "PET")
    words(c, 2.0, 0.85, "it says: this kind of chain", "mutedtext")
    words(c, 5.0, 4.6, "it does not say:", "mutedtext", "right")
    for y, t, ink in ((3.75, "What else is in it?", TWO), (2.6, "How long are the chains now?", ONE), (1.45, "Which way will it go? Is there a plant here?", RADICAL)):
        panel(c, 4.8, y - 0.42, 13.2, y + 0.42, ink, k=0.92)
        words(c, 5.1, y, t, "ink", "right")
