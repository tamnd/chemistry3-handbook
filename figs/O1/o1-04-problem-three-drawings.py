"""O1, Chapter 4, fig:psh-three-drawings. A problem: three drawings of one step, and one of them is right."""

from _o1_04 import bent, lone, page, state, step, words

from chb.figlib import FULL, figure

H = 2.75


@figure("o1-04-problem-three-drawings", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three drawings A, B and C of ethanoic acid and a hydroxide ion, each with two curved arrows. In A "
            "one arrow goes from a lone pair of the hydroxide ion to the oxygen atom of the OH group. In B one "
            "arrow goes from the lone pair to the hydrogen atom, and one from the line between oxygen and "
            "hydrogen to oxygen. In C the second arrow starts at the line between carbon and oxygen.")
def problem_three_drawings(c):
    page(c, FULL, H)
    m = step("ethanoic-acid-hydroxide")
    for t, x, y in (("A", 0.7, 5.1), ("B", 7.4, 5.1), ("C", 4.0, 1.7)):
        words(c, x - 0.35, y + 1.2, t, "accent")
        d, at = state(c, m, 1, x, y, bond=0.95, arrows=t == "B")
        if t == "B":
            continue
        pair = lone(d, m, 1, 6, at(5)) + [-0.1, 0.0]
        if t == "A":
            bent(c, pair, at(4) + [0.28, -0.14], -0.45 * -1)
            bent(c, (at(4) + at(5)) / 2 + [-0.03, 0.07], at(4) + [0.02, 0.27], -0.5)
        else:
            bent(c, pair, at(5) + [0.22, 0.0], 0.25)
            bent(c, (at(2) + at(4)) / 2 + [0.04, 0.08], at(4) + [0.0, 0.27], 0.5)
