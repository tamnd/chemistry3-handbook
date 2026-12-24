"""O2, Chapter 2, fig:add-ring-closes. The open form of glucose closes a ring of six. The arrows are those of the record, and the ring is beta-D-glucose."""

from _o2_02 import CENTRE, FULL, NEW, OLD, figure, np, page, record, ring, say, sign, sk, st

M = record("glucose-closes-its-ring")
H = 2.9


def inside(c, places, names):
    """Small numbers inside the ring, near their atoms."""
    m = np.mean(places, axis=0)
    for p, n in zip(places, names):
        c.text(tuple(m + 0.62 * (np.asarray(p) - m)), n, size="footnotesize", color=CENTRE)


@figure("o2-02-ring-closes-on-itself", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: the open form of D-glucose, folded so that the OH group at carbon atom 5 is near the C=O group of carbon atom 1. A curved arrow goes from a lone pair of this "
            "oxygen atom to carbon atom 1, and another one from the second line of C=O to its oxygen atom. Right: the closed ring of six, with carbon atoms 1 to 5 and one "
            "oxygen atom, and an OH group at carbon atom 1.")
def closes(c):
    page(c, FULL, H)
    y = 4.05
    d, p = st(c, M, 1, 3.4, y, bond=1.0, pairs=(15,))
    inside(c, [p(n) for n in (1, 2, 3, 4, 5)] + [p(15)], ["1", "2", "3", "4", "5", ""])
    ring(c, p(15), NEW, 0.27)
    ring(c, p(11), OLD, 0.27)
    ring(c, p(1), CENTRE, 0.17)
    sign(c, 7.0, y, "<=>", 1.1)
    say(c, 7.0, y + 1.1, "move A", "inside")
    e = sk(c, "beta-d-glucose", 10.6, y, bond=1.0, turn=-90)
    inside(c, [e.atom(n) for n in (6, 5, 4, 3, 2)] + [e.atom(7)], ["1", "2", "3", "4", "5", ""])
    ring(c, e.atom(7), NEW, 0.27)
    ring(c, e.atom(8), OLD, 0.34)
    ring(c, e.atom(6), CENTRE, 0.17)
    say(c, 3.4, 0.35, "open: 0.0026 \\% in water")
    say(c, 10.6, 0.35, "closed: a hemiacetal")
