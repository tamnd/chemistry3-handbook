"""T4, Chapter 12, Section 9. The wrong idea of the two acids beside the right one."""

import math

from _t4_12 import (
    CO_INK,
    FULL,
    METAL,
    NEWBOND,
    RIGHT,
    WRONG,
    cross,
    elements,
    figure,
    hook,
    mol,
    page,
    panel,
    says,
    tint,
    words,
)

H = 2.4


@figure("t4-12-error-joined-by-life", size=(FULL, H), kind="drawing",
        alt="Left, with a cross: a round microbe makes one acid and a tower another one, and a sign between the two says that they are not equal. Right, with a hook: a methyl group and a carbon monoxide sit side by side on a metal, an orange bond joins them, the methyl group lets go of the metal, and one molecule of acetic acid comes out.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.55, 6.55, 5.95, "only life can join carbon", WRONG)
    cross(c, 0.55, 5.55)
    c.path([(1.65 + 0.85 * math.cos(k * math.pi / 24), 3.95 + 0.52 * math.sin(k * math.pi / 24)) for k in range(48)], closed=True, color="#4D7C0F", width=1.4, fill=tint("#4D7C0F", 0.75))
    c.circle((1.45, 3.95), 0.2, color="#4D7C0F", width=1.0, fill=tint("#4D7C0F", 0.4))
    c.path([(4.75, 3.3), (4.75, 4.6), (5.0, 4.75), (5.25, 4.6), (5.25, 3.3)], closed=True, color="ink", width=1.4, fill=tint(METAL, 0.5))
    for x in (1.65, 5.0):
        c.path([(x, 3.15), (x, 2.55)], color="ink", width=1.4, arrow="->")
        mol(c, x, 1.95, "CH3COOH", 0.22)
    words(c, 3.3, 1.95, r"$\neq$", colour=WRONG)
    words(c, 1.65, 0.95, "a real one?")
    words(c, 5.0, 0.95, "an imitation?")

    panel(c, 6.85, 0.55, 13.35, 5.95, "a place where both partners meet", RIGHT)
    hook(c, 7.3, 5.55)
    c.path([(7.3, 1.6), (10.2, 1.6), (10.2, 2.3), (7.3, 2.3)], closed=True, color=METAL, width=1.2, fill=tint(METAL, 0.4))
    words(c, 8.75, 1.95, "metal")
    p, q = (8.15, 2.95), (9.2, 2.95)
    c.segment((p[0], 2.3), p, width=1.2, dash="dotted")
    c.segment((q[0], 2.3), q, width=1.8)
    c.segment(p, q, color=NEWBOND, width=4.0)
    c.segment(q, (9.65, 3.55), width=3.0, color=CO_INK)
    for d in ((-0.4, -0.1), (-0.25, 0.38), (0.2, 0.42)):
        elements.atom(c, (p[0] + d[0], p[1] + d[1]), "H", r=0.17, show="mark")
    elements.atom(c, p, "C", r=0.29, show="mark")
    elements.atom(c, q, "C", r=0.29, show="mark")
    elements.atom(c, (9.62, 3.52), "O", r=0.27, show="mark")
    words(c, 8.7, 4.35, "the new bond", colour=NEWBOND)
    c.segment((8.68, 4.1), (8.68, 3.1), color=NEWBOND, width=0.9)
    c.path([(10.3, 3.2), (11.0, 3.2)], color="ink", width=1.4, arrow="->")
    mol(c, 12.2, 3.2, "CH3COOH", 0.27)
    words(c, 12.0, 1.95, ["the molecule", "keeps no memory"])
    words(c, 10.1, 0.95, "one acid, and it does not matter who made it")
    says(c, 13.3, 0.25, "drawn as an idea")
