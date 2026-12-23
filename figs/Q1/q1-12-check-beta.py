"""Q1, Chapter 12, fig:huc-check-beta. Four questions on cards, and four values of beta under them."""

from _q1_12 import FULL, GAIN, KINETIC, STRUT, card, lines, page, tint

from chb.figlib import figure

QUESTIONS = (("How much heat", "for a molecule", "with three rings", "of six?"), ("How much heat", "for a chain", "of six atoms?"), ("Which light does", "hexatriene", "take in?"),
             ("How long is", "a bond in the", "ring of azulene?"))
VALUES = (("75 kJ/mol", "heat of benzene", GAIN), ("36 kJ/mol", "heat of butadiene", GAIN), ("350 kJ/mol", "light of ethene", KINETIC), ("446 kJ/mol", "light of butadiene", KINETIC))


@figure("q1-12-check-beta", size=(FULL, 2.4), kind="drawing",
        alt="Four cards with questions: the heat for a molecule with three rings of six, the heat for a chain of six atoms, the light that hexatriene takes in, the length of a bond in azulene. Under "
            "them four tickets: 75 from the heat of benzene, 36 from the heat of butadiene, 350 from the light of ethene, 446 from the light of butadiene.")
def cards(c):
    page(c, FULL, 2.4)
    for i, words in enumerate(QUESTIONS):
        x = 1.75 + 3.32 * i
        card(c, x - 1.55, 2.95, x + 1.55, 5.85)
        c.text((x - 1.4, 5.5), "ABCD"[i], pos="right", gap=0, color="muted")
        lines(c, x, 5.05 if len(words) == 4 else 4.85, *words, step=0.5)
    for i, (value, origin, colour) in enumerate(VALUES):
        x = 1.75 + 3.32 * i
        c.rounded_rect(x - 1.4, 0.45, x + 1.4, 1.95, 0.35, color=colour, fill=tint(colour, 0.88), width=0.9)
        lines(c, x, 1.45, value, color=colour)
        lines(c, x, 0.9, origin, size="footnotesize")
    c.text((6.73, 2.45), STRUT + "Which value goes to which question?", size="footnotesize", color="muted")
