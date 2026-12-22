"""F4, Chapter 13, fig:wor-five-words. One molecule and five words for it."""

from _f4_names import card
from _f4_skel import skeleton
from _f4_world import COUNT, MARK, MINUS, PLUS, VIOLET, page

from chb.figlib import FULL, figure, molecules

WORDS = ((6.73, 5.45, "\\emph{N}-(4-hydroxyphenyl)acetamide", 5.0, "by the rules of IUPAC", MARK, (6.73, 4.1)),
         (2.0, 4.0, "paracetamol", 2.6, "international", PLUS, (4.3, 3.35)), (11.45, 4.0, "acetaminophen", 2.9, "United States", COUNT, (9.2, 3.35)),
         (2.6, 0.95, "APAP", 1.6, "in small print", VIOLET, (4.45, 1.75)), (10.9, 0.95, "Zanzibrin", 2.2, "the brand of one company", MINUS, (8.9, 1.95)))


@figure("f4-13-one-molecule-five-words", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="The skeletal formula of paracetamol in the middle, with five words round it: N-(4-hydroxyphenyl)acetamide by the rules of "
            "IUPAC, paracetamol as the international name, acetaminophen in the United States, APAP in small print, and Zanzibrin, "
            "the invented brand of one company.")
def one_molecule_five_words(c):
    page(c, FULL, 2.4)
    skeleton(c, molecules.structure("structures/paracetamol.yaml"), (6.73, 2.7), 0.8)
    for x, y, words, w, note, colour, end in WORDS:
        card(c, x, y, words, w, note, colour)
        start = {5.45: (x, y - 0.8), 4.0: (x + (w / 2 + 0.1 if x < 6 else -w / 2 - 0.1), y - 0.1)}.get(y, (x + (w / 2 + 0.1 if x < 6 else -w / 2 - 0.1), y + 0.15))
        c.arrow(start, end, color=colour, width=1.0)
