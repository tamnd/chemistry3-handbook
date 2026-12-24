"""O2, Chapter 2, fig:add-summary. The hydrate, the ring and the acetal on one page, with the moves and the numbers."""

from _o2_02 import CENTRE, FULL, both, card, figure, molecules, move, page, ring, say, sk, word

H = 3.6


@figure("o2-02-summary-water-alcohol-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows. Water: ethanal is in balance with its hydrate by move A, constant 1.2, 55 %. An alcohol inside: open glucose is in balance with its ring by move A, 99.997 % closed. Two "
            "alcohol molecules: ethanal is in balance with its acetal by the moves A, L, A, constant 1.1, only with an acid.")
def summary(c):
    page(c, FULL, H)
    rows = ((7.7, "ethanal", 2, "ethane-1-1-diol", 2, "A", ("water", "adds"), ("a hydrate", "$K = 1.2$", "acid or base"), 0),
            (4.6, "glucose-open", 2, "beta-d-glucose", 6, "A", ("its own", "OH group"), ("a hemiacetal", "99.997 \\% closed", "acid or base"), -90),
            (1.5, "ethanal", 2, "1-1-diethoxyethane", 2, "A L A", ("two alcohol", "molecules"), ("an acetal", "$K = 1.1$", "only with acid"), 0))
    for y, a, i, b, j, moves, who, what, turn in rows:
        card(c, 0.05, y - 1.42, 13.4, y + 1.42)
        d = sk(c, a, 2.3, y, bond=0.55)
        ring(c, d.atom(i), CENTRE, 0.16)
        both(c, (4.95, y - 0.1), 1.1)
        word(c, moves, 5.5 - 0.6 * (len(moves.split()) - 1) / 2, y + 0.38)
        say(c, 5.5, y - 0.55, *who, lead=0.38)
        e = sk(c, b, 8.4, y, bond=0.55, turn=turn)
        ring(c, e.atom(j), CENTRE, 0.16)
        say(c, 11.9, y + 0.42, *what)
