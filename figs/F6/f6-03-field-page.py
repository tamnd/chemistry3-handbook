"""F6, Chapter 3, fig:scp-field. The strip of the volume with the word of this chapter in colour."""

from _f6_03 import FULL, KINDS, SOURCE, W, canvas, card, figure, letter, say, strip

ASK = (("D", "What did somebody do?"), ("S", "What did he see?"), ("T", "What did he think?"))


@figure("f6-03-field-page", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Fourteen fields in two rows, one for each chapter, with a date and a word. The third field is in colour: 1661, page. Under the question what stands on a page there are three boxes with the letters D, S and T: "
            "what did somebody do, what did he see, what did he think.")
def field(c):
    canvas(c, FULL, 1.95)
    strip(c, 0.1, W - 0.1, 4.85, 3)
    say(c, W / 2, 2.1, r"What stands on a \textbf{page}?", color=SOURCE)
    for k, (kind, words) in enumerate(ASK):
        x = 2.4 + 4.35 * k
        card(c, x - 2.0, 0.15, x + 2.0, 1.45, KINDS[kind][0], 0.93)
        letter(c, x, 1.08, kind)
        say(c, x, 0.5, words)
