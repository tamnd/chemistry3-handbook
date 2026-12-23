"""O1, Chapter 4, fig:psh-strip-map. The plan of the painted strip, with six fields and no result."""

from _o1_04 import YELLOW, page, ring, tint, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o1-04-lab-strip-map", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A long strip of paper with six rings on it, numbered 1 to 6. Under them stand the words water, soap "
            "water, vinegar, lemon juice, soap water and then vinegar, soap water and then lemon juice. The rings "
            "are empty.")
def lab_strip_map(c):
    page(c, FULL, H)
    c.rounded_rect(0.3, 1.5, 13.15, 4.0, 0.08, fill=tint(YELLOW, 0.25), color="muted", width=0.8)
    for k, lines in enumerate((("water",), ("soap", "water"), ("vinegar",), ("lemon", "juice"), ("soap water,", "then vinegar"),
                               ("soap water,", "then lemon"))):
        x = 1.4 + 2.12 * k
        ring(c, (x, 2.6), 0.62, "ink", 0.8, "dashed")
        words(c, x, 3.65, f"{k + 1}", "ink")
        for i, t in enumerate(lines):
            words(c, x, 1.05 - 0.42 * i, t)
