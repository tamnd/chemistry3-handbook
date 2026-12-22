"""F4, Chapter 13, fig:wor-summary. Five names, who gives each of them, and the question that each one answers."""

from _f4_world import COUNT, MARK, MINUS, PLUS, STRUT, VIOLET, page, tint

from chb.figlib import FULL, figure

ROWS = (("oganesson", "discoverers and IUPAC", "Which element?", PLUS), ("omeprazole", "World Health Organization", "Which substance is in it?", MARK),
        ("Zanzibrin", "a company", "Whose product is it?", MINUS), ("E 330", "food law", "Which additive was put in?", COUNT),
        ("KRKNYBCHXYNGOX", "the drawing itself", "Is it the same molecule?", VIOLET))


@figure("f4-13-summary-five-givers", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Five rows. Oganesson, given by the discoverers and IUPAC: which element? Omeprazole, given by the World Health Organization: "
            "which substance is in it? Zanzibrin, an invented brand of a company: whose product is it? E 330, given by food law: which "
            "additive was put in? KRKNYBCHXYNGOX, computed from the drawing itself: is it the same molecule?")
def summary_five_givers(c):
    page(c, FULL, 2.45)
    for x, words in ((2.0, "name"), (6.65, "given by"), (11.1, "answers")):
        c.text((x, 5.9), STRUT + words, color="mutedtext")
    for k, (name, giver, question, hue) in enumerate(ROWS):
        y = 4.55 - 1.11 * k
        c.rounded_rect(0.1, y, 3.9, y + 0.98, 0.12, fill=tint(hue, 0.84), color=hue, width=1.0)
        c.text((2.0, y + 0.49), STRUT + name, color=hue, box=(3.6, 0.4))
        c.text((6.65, y + 0.49), STRUT + giver)
        c.arrow((4.0, y + 0.49), (4.45, y + 0.49), color=hue, width=1.1)
        c.arrow((8.8, y + 0.49), (9.0, y + 0.49), color=hue, width=1.1)
        c.rounded_rect(9.05, y, 13.35, y + 0.98, 0.45, fill="white", color=hue, width=1.0)
        c.text((11.2, y + 0.49), STRUT + question, box=(4.0, 0.4))
