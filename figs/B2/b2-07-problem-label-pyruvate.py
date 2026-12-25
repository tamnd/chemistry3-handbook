"""B2, Chapter 7, fig:cit-problem-label. Pyruvate with the numbers of its carbon atoms."""

from _b2_07 import FULL, LABEL, carbon, figure, mol, page, ring, say

H = 1.75


@figure("b2-07-problem-label-pyruvate", size=(FULL, H), kind="structure",
        alt="The pyruvate ion with a ring around each carbon atom: 1 at the carboxylate, 2 at the C=O, 3 at the CH3. Beside it three chains of three discs, each with one labelled disc: at place 1, at place 2 and at place 3.")
def draw(c):
    page(c, FULL, H)
    d = mol(c, "pyruvate", 3.2, 2.3, bond=1.05)
    for n, t, dx, dy in ((4, "1", -0.35, -0.4), (2, "2", 0.35, 0.42), (1, "3", 0.42, -0.1)):
        ring(c, d.atom(n), 0.17, LABEL, 1.2)
        p = d.atom(n)
        say(c, p[0] + dx, p[1] + dy, t, color=LABEL)
    for k in range(3):
        x = 7.2 + 2.2 * k
        c.segment((x, 2.5), (x + 1.2, 2.5), width=1.2)
        for j in range(3):
            carbon(c, x + 0.6 * j, 2.5, j == k, 0.16)
        say(c, x + 0.6, 1.75, f"label at {k + 1}")
