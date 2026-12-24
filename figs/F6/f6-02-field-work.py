"""F6, Chapter 2, fig:alc-field. The strip of the volume with the word of this chapter in colour."""

from _f6_02 import FULL, SOURCE, W, card, figure, page, say, strip

NAMES = (("a name on a book", "Jabir"), ("a name in a kitchen", "Maria"), ("a name for people", "alchemist"))


@figure("f6-02-field-work", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Fourteen fields in two rows, one for each chapter, with a date and a word. The second field is in colour: about 300, name. Under the question what stands behind a name there are three boxes: a name on a book, Jabir; "
            "a name in a kitchen, Maria; a name for people, alchemist.")
def field(c):
    page(c, FULL, 1.95)
    strip(c, 0.1, W - 0.1, 4.85, 2)
    y = 1.35
    say(c, W / 2, 2.1, r"What stands behind a \textbf{name}?", color=SOURCE)
    for k, (words, name) in enumerate(NAMES):
        x = 2.4 + 4.35 * k
        card(c, x - 2.0, 0.15, x + 2.0, y, SOURCE, 0.93)
        say(c, x, 1.0, words)
        say(c, x, 0.5, r"\textbf{" + name + "}", color=SOURCE)
