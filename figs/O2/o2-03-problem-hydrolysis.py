"""O2, Chapter 3, fig:imi-problem-back. The five frames of the way back, out of order, for the problem."""

from _o2_03 import FULL, card, corner, figure, frame, page, step, tag

way = step("water-and-the-imine-of-benzaldehyde")
H = 3.2
CARDS = {"A": 4, "B": 2, "C": 5, "D": 1, "E": 3}          # the letter of a card and its state in the record


@figure("o2-03-problem-hydrolysis", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Five cards. A: a carbon atom with OH and an amine with a plus sign; the pair of the C-N bond goes to nitrogen and a pair of oxygen comes "
            "down. B: an ion with C=N plus, and water attacks its carbon atom. C: an aldehyde with a proton on oxygen, and an amine that takes it. D: "
            "the imine takes a proton from H3O plus. E: a carbon atom with OH2 plus and an amine, and a water molecule that carries a proton.")
def problem(c):
    page(c, FULL, H)
    for k, (t, n) in enumerate(CARDS.items()):
        row, col = divmod(k, 3)
        x = 0.1 + 4.45 * col + (2.2 if row else 0)
        y = 4.1 if row == 0 else 0.1
        card(c, x, y, x + 4.3, y + 3.85)
        tag(c, x + 0.38, y + 3.47, t)
        frame(c, way, n, x + 2.2, y + 1.75, bond=0.68, middle=True, traffic=n in (1, 3, 5))
    corner(c, 13.35, 0.9, "acid")
