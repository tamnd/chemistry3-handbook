"""F6, Chapter 7, fig:krl-check-vote. Six sentences for the check question on what a vote can settle."""

from _f6_07 import FULL, GREY, INK, card, figure, page, say


CARDS = (["We call the smallest amount", "in a molecule an atom."], ["In 60 parts of the acid", "there are 24 of carbon."], ["A doubled weight gets a bar", "through its letter."],
         ["A molecule of its vapour", "weighs 60."], ["An atom of oxygen weighs 16,", "and not 8."], ["There are atoms."])


@figure("f6-07-check-vote", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Six cards with a letter and a sentence. a: We call the smallest amount in a molecule an atom. b: In 60 parts of the acid "
            "there are 24 of carbon. c: A doubled weight gets a bar through its letter. d: A molecule of its vapour weighs 60. "
            "e: An atom of oxygen weighs 16, and not 8. f: There are atoms.")
def check_vote(c):
    page(c, FULL, 1.75)
    for k, words in enumerate(CARDS):
        x0, y1 = 0.05 + 4.5 * (k % 3), 4.35 - 2.2 * (k // 3)
        card(c, x0, y1 - 2.0, x0 + 4.36, y1, GREY)
        say(c, x0 + 0.3, y1 - 0.4, "abcdef"[k], color=GREY, pos="right")
        say(c, x0 + 2.18, y1 - (1.0 if len(words) == 2 else 1.2), words, lead=0.48, color=INK)
