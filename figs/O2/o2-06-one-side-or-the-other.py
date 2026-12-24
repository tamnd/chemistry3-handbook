"""O2, Chapter 6, fig:alp-sides. 2-Methylcyclohexan-1-one and its two enolates."""

from _o2 import CENTRE, page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape
from _o2_06 import KETO_INK, halo

from chb.figlib import FULL, figure

H = 2.35
ME, C2, C3, C4, C5, C6, C1, O = (2 * S, 1), (S, 0.5), (S, -0.5), (0, -1), (-S, -0.5), (-S, 0.5), (0, 1), (0, 2)
KETONE = shape("2-methylcyclohexan-1-one", "CC1([H])CCCC([H])([H])C1=O", [ME, C2, (1.72, 0.12), C3, C4, C5, C6, (-1.32, 1.3), (-1.78, 0.32), C1, O])
OPEN = shape("enolate, open side", "CC1CCCC=C1[O-]", [ME, C2, C3, C4, C5, C6, C1, O])
CLOSED = shape("enolate, side of the methyl group", "CC1=C([O-])CCCC1", [ME, C2, C1, O, C6, C5, C4, C3])


@figure("o2-06-one-side-or-the-other", size=(FULL, H), aspect="auto", kind="structure",
        alt="In the middle a ring of six with C=O at the top. Beside it stand a CH2 on the left with its two H atoms and a CH with a methyl group on the right with its one H atom. An arrow to the left leads to the enolate with C=C on the open side. "
            "An arrow to the right leads to the enolate with C=C on the side of the methyl group.")
def sides(c):
    page(c, FULL, H)
    y, b = 3.25, 0.78
    d = middle(c, KETONE, 6.75, y, b)
    for k in (8, 9):
        halo(c, d.atom(k), CENTRE)
    halo(c, d.atom(3), KETO_INK)
    d = middle(c, OPEN, 1.8, y, b)
    halo(c, (d.atom(6) + d.atom(7)) / 2, CENTRE, 0.42)
    d = middle(c, CLOSED, 11.6, y, b)
    halo(c, (d.atom(2) + d.atom(3)) / 2, KETO_INK, 0.42)
    c.path([(4.65, y), (3.4, y)], color=CENTRE, width=1.3, arrow="->")
    c.path([(8.8, y), (10.05, y)], color=KETO_INK, width=1.3, arrow="->")
    say(c, 1.8, 0.95, "from the open side:", CENTRE)
    say(c, 1.8, 0.5, "forms faster", CENTRE)
    say(c, 6.75, 0.5, "the ketone")
    say(c, 11.6, 0.95, "from the methyl side:", KETO_INK)
    say(c, 11.6, 0.5, "more stable", KETO_INK)


