"""Q2, Chapter 1, fig:pln-summary. The chapter in five boxes."""
from _q2_01 import BAD, FORCE, FULL, GOOD, HYBRID, WAVE, box, card, figure, lines, page

BOXES = (("question", ("Which shape", "lies lower?"), HYBRID), ("difference", ("bent − straight,", "same atoms"), GOOD), ("model", ("one molecule", "in empty space"), WAVE),
         ("allowed error", ("0.5 kJ/mol:", "4 is too much"), FORCE), ("test", ("butane: 2.8", "is measured"), "#0E7490"))


@figure("q2-01-summary-question-to-number", size=(FULL, 2.6), kind="drawing",
        alt="Five coloured boxes in a row with arrows: question, which shape lies lower; difference, bent minus straight; model, one still molecule in empty space; allowed error, 0.5 kilojoules per mole, so 4 is too much; test, butane, which was measured. "
            "Below, a red total energy of minus 200,000 with the words means nothing, and a green difference with its error with the words means something.")
def summary(c):
    page(c, FULL, 2.6)
    for i, (name, words, colour) in enumerate(BOXES):
        x = 1.35 + 2.69 * i
        lines(c, x, 6.15, name, color=colour)
        box(c, x - 1.24, 4.35, x + 1.24, 5.75, *words, color=colour, k=0.88)
        if i < 4:
            c.arrow((x + 1.24, 5.05), (x + 1.45, 5.05), color="ink", width=1.2)
    for x0, colour, top, low in ((0.6, BAD, "−199 608 kJ/mol", "one total energy: it answers no question"), (7.0, GOOD, "50 ± 4 kJ/mol", "a difference with its error: it does")):
        card(c, x0, 0.4, x0 + 5.9, 2.9, color=colour, width=1.4)
        lines(c, x0 + 2.95, 2.1, top, color=colour)
        lines(c, x0 + 2.95, 1.2, low)
