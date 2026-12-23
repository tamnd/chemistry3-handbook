"""O1, Chapter 13, fig:oxy-answer-order. The order that works, and two orders in which a card does nothing."""

from _o1_13 import WRONG, cross, hook, lines, page, shape, way

from chb.figlib import FULL, figure

H = 2.6
ROWS = (("BCA", ("but-1-ene", "butan-1-ol", "butyl-tosylate", "1-methoxybutane"), None),
        ("C", ("but-1-ene", "but-1-ene"), "nothing: there is no OH"),
        ("BA", ("but-1-ene", "butan-1-ol", "butan-1-ol"), "nothing: OH does not leave"))
X = (1.3, 4.6, 7.95, 11.9)


@figure("o1-13-answer-order-of-steps", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows. The first works: but-1-ene, card B, butan-1-ol, card C, butyl tosylate, card A, 1-methoxybutane. In the second card C comes first, and but-1-ene stays. In the third card B gives butan-1-ol, and then "
            "card A does nothing.")
def answer(c):
    page(c, FULL, H)
    for j, (cards, names, said) in enumerate(ROWS):
        y = 5.6 - 2.1 * j
        (hook if said is None else cross)(c, 0.35, y + 0.7, 0.18)
        for k, name in enumerate(names):
            if name == "butyl-tosylate":
                c.polyline([(X[k] - 1.3 + 0.47 * i, y + (0.13 if i % 2 else -0.13)) for i in range(4)] + [(X[k] + 0.47, y - 0.065)], color="ink", width=0.9)
                c.text((X[k] + 0.93, y - 0.13), "$\\mathrm{OTs}$")
            else:
                shape(c, name, X[k], y, bond=0.54)
        for k, card in enumerate(cards):
            x = (2.65, 5.85, 9.65)[k]
            way(c, x, y, 0.75, above=card)
        if said:
            lines(c, X[len(names) - 1] + 2.9, y, said.replace(": ", ":|").split("|"), WRONG)
