"""O1, Chapter 4, fig:psh-charges. The atom that gives goes up by one, and the atom that gets goes down by one."""

from _o1 import POOR, RICH
from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 3.05
ROWS = [("chloride-and-tertiary-cation", (5, 2), (), "Cl", "C"), ("tertiary-chloride-opens", (2, 5), (), "C", "Cl"),
        ("protonated-methanal-two-drawings", (2, 1), (1,), "O", "C")]


def sign(n):
    return {0: "0", 1: "$+1$", -1: "$-1$"}[n]


@figure("o1-04-charges-follow", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three steps with one arrow each, and a table. Chloride and a carbon atom with a plus sign: chlorine goes from minus 1 to 0, "
            "carbon from plus 1 to 0. A bond from carbon to chlorine breaks: carbon goes from 0 to plus 1, chlorine from 0 to "
            "minus 1. A lone pair of oxygen becomes a second line: oxygen goes from 0 to plus 1, carbon from plus 1 to 0.")
def charges(c):
    page(c, FULL, H)
    words(c, 9.1, 7.3, "gives: up by 1", RICH)
    words(c, 11.9, 7.3, "gets: down by 1", POOR)
    for i, (name, (giver, taker), letters, g, t) in enumerate(ROWS):
        y = 5.85 - 2.3 * i
        m = step(name)
        a, b = m.states
        q = [s.mol.atoms[s.index[n]].charge for n in (giver, taker) for s in (a, b)]
        assert q[1] - q[0] == 1 and q[3] - q[2] == -1
        d, _ = state(c, m, 1, 0.5, y, bond=0.8 if i < 2 else 1.1, letters=letters)
        x = 4.1
        c.path([(x, y), (x + 0.7, y)], width=0.8, arrow="<->" if i == 2 else "->")
        state(c, m, 2, x + 1.0, y, bond=0.8 if i < 2 else 1.1, letters=letters, arrows=False)
        words(c, 9.1, y, f"{g}: {sign(q[0])} to {sign(q[1])}")
        words(c, 11.9, y, f"{t}: {sign(q[2])} to {sign(q[3])}")
        if i:
            c.segment((0.2, y + 1.15), (13.2, y + 1.15), color="light", width=0.8)
