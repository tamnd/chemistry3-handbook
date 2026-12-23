"""O2, Chapter 2, fig:add-lab-cards. Eight particles in no order: six from the way to the acetal, and two jokers."""

from _o2_02 import FULL, card, figure, page, sk, tag

H = 3.0
CARDS = (("a", "protonated-1-ethoxyethanol-at-oh"), ("b", "protonated-1-ethoxyethanol-at-or"), ("c", "1-ethoxyethanolate"), ("d", "1-ethoxyethyl-cation"),
         ("e", "protonated-ethanal"), ("f", "protonated-1-1-diethoxyethane"), ("g", "1-ethoxyethanol"), ("h", "ethoxide"))


@figure("o2-02-lab-six-cards", size=(FULL, H), aspect="auto", kind="structure",
        alt="Eight cards with the letters a to h. a: a carbon atom with CH3, an OR group and an OH2 group with a positive charge. b: with an OH group and an OR group that has a proton and a "
            "positive charge. c: with an OR group and a negative oxygen atom. d: a cation with C=O and a chain at the oxygen atom. e: ethanal with a proton at the oxygen atom. f: with "
            "an OR group and an OR group that has a proton and a positive charge. g: with an OH group and an OR group. h: a free ion CH3CH2O minus.")
def cards(c):
    page(c, FULL, H)
    w, h = 3.31, 3.65
    for k, (letter, name) in enumerate(CARDS):
        x0, y0 = 0.05 + 3.363 * (k % 4), 3.87 if k < 4 else 0.05
        card(c, x0, y0, x0 + w, y0 + h)
        tag(c, x0 + 0.36, y0 + h - 0.36, letter)
        sk(c, name, x0 + w / 2, y0 + h / 2 - 0.2, bond=0.62, h=(4,) if letter == "b" else ())
