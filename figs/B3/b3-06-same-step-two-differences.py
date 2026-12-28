"""B3, Chapter 6, fig:trx-same-step. The step of Chapter 4 with the two differences of RNA: an OH group on carbon 2' of each sugar, and U, which is T without its methyl group."""

import math

from _b3 import page, tint
from _b3_01 import words
from _b3_04 import OXYGEN, adding, atom, bond
from chb.figlib import FULL, figure

NEW = "#86198F"


def six(c, x, y, methyl, r=0.55):
    """The ring of U or T; carbon 5 is at the upper left, nitrogen 1 below."""
    p = [(x + r * math.cos(math.radians(90 - 60 * k)), y + r * math.sin(math.radians(90 - 60 * k))) for k in range(6)]
    for k in range(6):
        bond(c, p[k], p[(k + 1) % 6], 2 if k == 4 else 1)
    for k, d in ((0, 90), (2, -30)):
        q = (p[k][0] + 0.5 * math.cos(math.radians(d)), p[k][1] + 0.5 * math.sin(math.radians(d)))
        bond(c, p[k], q, 2)
        atom(c, *q, "O", OXYGEN, 0.18)
    atom(c, *p[1], "NH", "#1D4ED8", 0.2)
    atom(c, *p[3], "N", "#1D4ED8", 0.18)
    bond(c, (p[3][0], p[3][1] - 0.18), (p[3][0], p[3][1] - 0.48))
    q = (p[5][0] - 0.45, p[5][1] + 0.26)
    if methyl:
        bond(c, p[5], q)
        c.circle((q[0] - 0.18, q[1] + 0.05), 0.33, fill=tint("#B45309", 0.8), color="#B45309", width=0.9)
        words(c, q[0] - 0.18, q[1] + 0.05, r"$\mathrm{CH}_3$")


@figure("b3-06-same-step-two-differences", size=(FULL, 2.55), aspect="auto", kind="mechanism",
        alt="Left, the step that adds a letter: the oxygen at the end of the strand attacks the first phosphorus, and the oxygen on the far side leaves with two phosphates, with two magnesium ions above. Both sugars have an OH group on carbon 2 prime, in a purple field. Right, the rings of T and U: T has a methyl group and U has none.")
def same_step(c):
    page(c, FULL, 2.55)
    x, y = 2.35, 3.35
    s = 0.5
    a = (x - 1.45 + s * math.cos(math.radians(18)), y + 0.95 + s * math.sin(math.radians(18)))
    q = (x - 0.6, y + 1.1)
    bond(c, a, q)
    t = (x + 2.6 + 1.35 + s * math.cos(math.radians(-54)), y - 2.1 + s * math.sin(math.radians(-54)))
    v = (t[0] + 0.45, t[1] - 0.3)
    bond(c, t, v)
    e = (x + 2.6 + 1.35 + s * math.cos(math.radians(-126)), y - 2.1 + s * math.sin(math.radians(-126)))
    bond(c, e, (e[0] - 0.4, e[1] - 0.3))
    adding(c, x, y)
    words(c, e[0] - 0.65, e[1] - 0.35, "OH")
    for u in (q, v):
        c.rounded_rect(u[0] - 0.12, u[1] - 0.2, u[0] + 0.62, u[1] + 0.24, 0.08, fill=tint(NEW, 0.8), color=NEW, width=0.9)
        words(c, u[0] + 0.25, u[1] + 0.02, "OH", colour=NEW)
    words(c, v[0] + 0.8, v[1] + 0.02, r"on carbon 2\textquotesingle{}", "right", NEW)
    six(c, 12.35, 4.85, True)
    words(c, 12.85, 3.9, "T")
    six(c, 12.35, 1.9, False)
    words(c, 12.85, 0.95, "U")
