"""O3, Chapter 1: answer label in a ring."""

from _o3_01 import IN, MODELS, R3, frame, general, heavy, page, tag

from chb.figlib import FULL, figure

CHAIN = "[O-:2][C:4](=[O:5])[CH2:11][CH2:10][CH2:9][CH2:8][CH2:7][OH:6]"
SPOTS = {n: (R3 * k, 0.25 * (-1) ** (k + 1)) for k, n in enumerate((2, 4, 11, 10, 9, 8, 7, 6))}
SPOTS[5] = (R3, 1.25)


@figure("o3-01-answer-label-in-a-ring", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Two chains from the opened ring, each with an ion of an acid at one end, five CH2 groups and an OH group at the other "
            "end. In model A the small number 18 is at the acid end. In model B it is at the oxygen atom of the OH group.")
def answer_label_in_a_ring(c):
    page(c, FULL, 2.35)
    for letter, y in (("A", 4.45), ("B", 1.5)):
        frame(c, 0.12, y - 1.35, 13.4, y + 1.4, MODELS[letter], 0.95)
        tag(c, letter, 0.65, y + 0.9)
        d, at = general(c, CHAIN, SPOTS, 3.2, y + 0.1, bond=0.95, colours={2 if letter == "A" else 6: IN})
        heavy(c, at(2 if letter == "A" else 6), side=(0.05, -0.47))
