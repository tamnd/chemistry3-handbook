"""M1, Chapter 12, fig:rop-summary. Three rings, the bond that opens, and the unit of the chain."""

from _m1_12 import FULL, GREY, HOT, W, brackets, draw, figure, math, molecules, page, panel, piece, shape, words

H = math.sqrt(3) / 2
RINGS = (("caprolactam", "caprolactam", ("C", "N"), 1), ("L-lactide", "l-lactide", ("C", "O"), 1), ("cyclooctene", "cyclooctene-cis", ("C", "C"), 2))


@figure("m1-12-summary-three-openings", size=(FULL, 2.5), kind="structure",
        alt="Three panels. Caprolactam opens at the bond between the C=O carbon and the nitrogen atom and gives nylon 6. L-Lactide opens at the bond between the C=O carbon and an oxygen atom of the ring and gives polylactide. Cyclooctene opens at the double bond and gives a chain that keeps a double bond in each unit.")
def f(c):
    page(c, FULL, 2.5)
    wide = W / 3
    for k, (name, record, ends, order) in enumerate(RINGS):
        x = (k + 0.5) * wide
        panel(c, x - wide / 2 + 0.06, 0.05, x + wide / 2 - 0.06, 6.25, k=0.95)
        words(c, x, 5.85, r"\textbf{" + name + "}")
        d = shape(c, record, x, 4.4, bond=0.58)
        mol = d.mol
        for b in mol.bonds:                          # the bond that opens: C(=O)-N, the first C(=O)-O of the ring, or C=C
            i, j = b.a, b.b
            if mol.atoms[i].symbol != "C":
                i, j = j, i
            if (mol.atoms[i].symbol, mol.atoms[j].symbol) != ends or b.order != order:
                continue
            if order == 1 and not any(e.order == 2 and i in (e.a, e.b) for e in mol.bonds):
                continue
            break
        p, q = d.at[i], d.at[j]
        m, u = (p + q) / 2, (q - p) / math.dist(p, q)
        c.segment((m[0] - 0.34 * u[1], m[1] + 0.34 * u[0]), (m[0] + 0.34 * u[1], m[1] - 0.34 * u[0]), color=HOT, width=2.4)
    c.arrow((0.5 * wide, 3.15), (0.5 * wide, 2.65), color="ink", width=1.2)
    c.arrow((1.5 * wide, 3.15), (1.5 * wide, 2.65), color="ink", width=1.2)
    c.arrow((2.5 * wide, 3.15), (2.5 * wide, 2.65), color="ink", width=1.2)
    b, y = 0.45, 1.5
    for k, tokens in enumerate((["N", "C", "C", "C", "C", "C", "CO"], ["O", "CM", "CO"])):
        n = len(tokens)
        _, at = piece(c, tokens, (k + 0.5) * wide - 0.5 * H * b * (n + 1), y, bond=b, up=False)
        brackets(c, (at(-1)[0] + at(0)[0]) / 2 - 0.03, y - 0.5, (at(n - 1)[0] + at(n)[0]) / 2 + 0.05, y + 1.0)
    smiles = "[CH2:1]=[CH:2]" + "".join(f"[CH2:{n}]" for n in range(3, 9)) + "[CH:9]=[CH2:10]"
    _, at = draw(c, smiles, {n: (H * (n - 1), 0.5 * (n % 2)) for n in range(1, 11)}, 2.5 * wide - 4.5 * H * b, y + 0.5 * b, bond=b)
    brackets(c, (at(1)[0] + at(2)[0]) / 2, y - 0.5, (at(9)[0] + at(10)[0]) / 2, y + 1.0)
    for k, t in enumerate(("nylon 6", "polylactide", "its chain")):
        words(c, (k + 0.5) * wide, 0.42, t, GREY)
    assert molecules
