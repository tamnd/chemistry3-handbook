"""F4, Chapter 5, fig:ske-ledger. The hydrogens of four substances against the most that their carbons can carry."""

from _f4_skel import COUNT, MARK, page, tint

from chb.figlib import FULL, figure, molecules

FOUR = [molecules.structure(p) for p in ("structures/hexane.yaml", "structures/ibuprofen.yaml", "structures/caffeine.yaml",
                                         "structures/retinol.yaml")]
SHORT = (("hexane", 0), ("ibuprofen", 5), ("caffeine", 6), ("retinol", 6))
U = 0.197                                          # one hydrogen on the page, in cm


def most(mol):
    """The hydrogens of a molecule with these C and N, without a ring or a double line."""
    k = mol.counts
    return 2 * k["C"] + 2 + k.get("N", 0)


@figure("f4-05-unsaturation-ledger", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Four bars of hydrogens. Hexane has 14 of 14. Ibuprofen has 18 of 28, and 10 are missing, 5 pairs. Caffeine has 10 of 22, and 12 are "
            "missing, 6 pairs. Retinol has 30 of 42, and 12 are missing, 6 pairs.")
def unsaturation_ledger(c):
    page(c, FULL, 2.15)
    for y, mol, (name, n) in zip((4.55, 3.5, 2.45, 1.4), FOUR, SHORT, strict=True):
        h, m = mol.counts["H"], most(mol)
        assert (m - h) == 2 * n, name
        c.text((2.0, y), r"\strut " + name, pos="left", gap=0)
        c.polygon([(2.3, y - 0.27), (2.3 + U * h, y - 0.27), (2.3 + U * h, y + 0.27), (2.3, y + 0.27)], fill=tint(MARK, 0.45), color=MARK, width=1.0)
        c.text((2.3 + U * h / 2, y), rf"\strut {h} H")
        for k in range(n):
            x = 2.3 + U * (h + 2 * k)
            c.polygon([(x, y - 0.27), (x + 2 * U, y - 0.27), (x + 2 * U, y + 0.27), (x, y + 0.27)], fill=tint(COUNT, 0.85), color=COUNT, width=0.8)
        c.text((2.3 + U * m + 0.2, y), rf"\strut {n} {'pairs' if n else 'pairs missing'}", pos="right", gap=0, color=COUNT)
    c.text((6.7, 0.4), r"\strut full bar: the most that fit; each small box: one missing pair")
