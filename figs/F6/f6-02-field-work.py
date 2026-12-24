"""F6, Chapter 2, fig:alc-field. The strip of the volume with the word of this chapter in colour."""

from _f6_02 import FULL, SOURCE, W, card, figure, page, say, strip

NAMES = (("a name on a book", "Jabir"), ("a name in a kitchen", "Maria"), ("a name for people", "alchemist"))


@figure("f6-02-field-work", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Fourteen fields in two rows, one for each chapter, with a date and a word. The second field is in colour: about 300, name. Three lines go from it to three boxes: a name on a book, Jabir; "
            "a name in a kitchen, Maria; a name for people, alchemist.")
def field(c):
    page(c, FULL, 1.95)
    at = strip(c, 0.1, W - 0.1, 4.85, 2)
    y = 1.35
    for k, (words, name) in enumerate(NAMES):
        x = 2.4 + 4.35 * k
        c.path([(at[2][0], 2.58), (at[2][0], 2.0), (x, 2.0), (x, y + 0.12)] if k else [(at[2][0], 2.58), (x, y + 0.12)], color=SOURCE,
               width=1.0, arrow="->")
        card(c, x - 2.0, 0.15, x + 2.0, y, SOURCE, 0.93)
        say(c, x, 1.0, words)
        say(c, x, 0.5, r"\textbf{" + name + "}", color=SOURCE)
