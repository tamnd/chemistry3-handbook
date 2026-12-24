"""A2, Chapter 12, fig:hnd-look-here. The one centre of carvone and its four different neighbours."""

from _a2_12 import CENTRE, FULL, draw, figure, letter, np, page, ranked, record, star, words


@figure("a2-12-look-here-first", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="The skeletal formula of R carvone, a ring of six carbon atoms with an oxygen atom and two side groups. One corner has a red ring. The numbers 1 to 4 "
            "stand at its neighbours, and a list names them: the ring on the way to the oxygen, the ring on the way to the double bond, a branch of three carbon atoms, a hydrogen atom.")
def look(c):
    page(c, FULL, 2.75)
    mol = record("carvone-r")
    assert letter(mol, 5) == "R" and len(ranked(mol, 5)) == 4
    d = draw(c, mol, 3.75, 3.45, 1.35, h=(5,))
    p = np.asarray(d.atom(5), float)
    star(c, p, 0.36, CENTRE, 2.2)
    names = ((6, 0.0, 0.42, ("the ring, on the way", "to the oxygen")), (4, 0.42, 0.0, ("the ring, on the way", "to the double bond")),
             (9, 0.03, -0.55, ("a branch of three", "carbon atoms")), (None, -0.4, 0.3, ("a hydrogen", "")))
    assert mol.atoms[7].symbol == "O" and mol.atoms[6].symbol == "C"
    for k, (n, dx, dy, two) in enumerate(names):
        q = np.asarray(d.atom(n), float) if n else p + (-1.15, -0.66)
        y = 5.75 - 1.5 * k
        for at in (q + (dx, dy), np.array([8.55, y - 0.21 if two[1] else y])):
            c.circle(tuple(at), 0.23, color="ink", fill="white", width=0.9)
            words(c, *at, str(k + 1))
        for j, t in enumerate(two):
            if t:
                words(c, 9.05, y - 0.42 * j, t, pos="right")
