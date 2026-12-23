"""O1, Chapter 4, fig:psh-check-order. Four states of a mechanism in the wrong order, for the check question."""

from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 3.05


@figure("o1-04-check-order-the-steps", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four drawings without arrows. A: a carbon atom with three groups and a water molecule bound to it by an oxygen "
            "atom with a plus sign, and a molecule of water. B: a carbon atom with three groups and chlorine, and two "
            "molecules of water. C: an alcohol, a carbon atom with three groups and OH, and an oxonium ion. D: a chloride "
            "ion, a carbon atom with three groups and a plus sign, and two molecules of water.")
def check_order_the_steps(c):
    page(c, FULL, H)
    m = step("tertiary-chloride-and-water")
    for t, k, x, y, b in (("A", 3, 0.6, 5.9, 0.85), ("B", 1, 7.5, 5.9, 0.85), ("C", 4, 0.6, 1.8, 0.85), ("D", 2, 7.2, 1.8, 0.68)):
        state(c, m, k, x, y, bond=b, arrows=False)
        words(c, 0.35 if x < 6 else 7.0, y + 1.45, t, "accent")
    c.segment((6.65, 0.2), (6.65, 7.6), color="light", width=0.8)
    c.segment((0.2, 3.75), (13.2, 3.75), color="light", width=0.8)
