"""O2, Chapter 9, fig:bnz-check-drawings. The two drawings of benzene and four sentences. Two of the sentences are wrong."""

from _o2_09 import page, resonance, sticks, tag, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-09-check-what-is-wrong", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two drawings of benzene with a double-headed arrow between them, and four sentences. A: All six bonds have the same length. B: Benzene is a mixture of two molecules that turn into "
            "each other. C: The two drawings show the same six electrons. D: A bond with two lines is shorter than a bond with one line.")
def sentences(c):
    page(c, FULL, H)
    y = 2.25
    sticks(c, 1.05, y, 6, (0, 2, 4), bondlength=0.9, width=1.3)
    resonance(c, 2.1, y, 0.75)
    sticks(c, 3.9, y, 6, (1, 3, 5), bondlength=0.9, width=1.3)
    rows = (("A", ("All six bonds have the same length.",)), ("B", ("Benzene is a mixture of two molecules", "that turn into each other.")),
            ("C", ("The two drawings show the same six electrons.",)), ("D", ("A bond with two lines is shorter", "than a bond with one line.")))
    top = 4.05
    for letter, text in rows:
        tag(c, 5.6, top, letter)
        for k, t in enumerate(text):
            words(c, 6.05, top - 0.45 * k, t, pos="right")
        top -= 0.85 + 0.45 * (len(text) - 1)
