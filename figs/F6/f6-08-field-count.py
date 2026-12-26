"""F6, Chapter 8, fig:smo-field. The strip of the volume with the word of this chapter in colour."""

from _f6_08 import FULL, GREY, SOURCE, W, arrow, canvas, card, figure, say, strip

STEPS = ("Choose a shape.", "Count its patterns.", "Look at the shelf.")


@figure("f6-08-field-count", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Fourteen fields in two rows, one for each chapter, with a date and a word. The eighth field is in colour: 1858, count. Below stand three boxes with arrows between them: Choose a shape. Count its patterns. Look at the shelf.")
def field(c):
    canvas(c, FULL, 1.75)
    strip(c, 0.1, W - 0.1, 4.35, 8)
    say(c, W / 2, 1.6, r"How many bottles should there be? \textbf{Count} them.", color=SOURCE)
    for k, words in enumerate(STEPS):
        x = 2.35 + 4.38 * k
        card(c, x - 1.75, 0.15, x + 1.75, 0.95, SOURCE, 0.93)
        say(c, x, 0.55, words)
        if k:
            arrow(c, (x - 2.55, 0.55), (x - 1.83, 0.55), GREY)
