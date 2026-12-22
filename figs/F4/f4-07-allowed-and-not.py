"""F4, Chapter 7, fig:arr-allowed-and-not. Four pairs of drawings: which may have the two-headed arrow between them."""

from _f4_arrows import WRONG, arrow
from _f4_tags import cross, hook, page

from chb.figlib import FULL, figure, molecules
from chb.molecule import molecule

H = 2.95
# The records of these molecules in structures/ hang the hydrogen atom and the oxygen atoms elsewhere. Here the atoms of a pair must
# stand in the same places, so the two drawings get their places in this program.
ROW, BENT = [[-1, 0], [0, 0], [1, 0]], [[-0.866, -0.5], [0, 0], [0.866, -0.5]]
CYANIDE = {"smiles": "[H]C#N", "formula": "CHN", "layout": {"xy": ROW}}
ISOCYANIDE = {"smiles": "[C-]#[N+][H]", "formula": "CHN", "layout": {"xy": ROW}}
NITRITE = {"smiles": "O=N[O-]", "formula": "NO2", "charge": -1, "layout": {"xy": BENT}}
DIOXIDE = {"smiles": "O=[N+][O-]", "formula": "NO2", "open": [2], "layout": {"xy": BENT}}
PAIRS = [("two", "mechanisms/ethanoate-two-drawings.yaml", 24, 24, "atoms stay"),
         ("two", "mechanisms/ozone-two-drawings.yaml", 18, 18, "atoms stay"),
         (CYANIDE, ISOCYANIDE, 10, 10, "H has moved"),
         (NITRITE, DIOXIDE, 18, 17, "one electron is gone")]


def outer(mol):
    """The outer electrons of a drawing: those of its atoms and those of its charge."""
    return sum({"H": 1, "C": 4, "N": 5, "O": 6}[s] * n for s, n in mol.counts.items()) - mol.charge


@figure("f4-07-allowed-and-not", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four pairs of drawings. Allowed: the two drawings of the acetate ion, 24 outer electrons in each, and the two of "
            "ozone, 18 in each. Not allowed: hydrogen cyanide HCN and hydrogen isocyanide CNH, 10 in each, where a hydrogen atom "
            "has moved. Not allowed: the nitrite ion with 18 outer electrons and nitrogen dioxide with 17.")
def allowed_and_not(c):
    page(c, FULL, H)
    c.segment((6.7, 0.3), (6.7, 7.2), color="light", width=0.8)
    c.segment((0.2, 3.65), (13.2, 3.65), color="light", width=0.8)
    for i, (a, b, n, m, words) in enumerate(PAIRS):
        x, y = 0.3 + 6.7 * (i % 2), 5.75 - 3.55 * (i // 2)
        good = a == "two"
        if good:
            rec = molecules.mechanism(b)
            mols = [s.mol for s in rec.states]
            draw = [lambda cc, p, k=k, rec=rec: molecules.state(cc, rec, k, p, bond=0.76, arrows=False, letters=(1,) if len(rec.states[0].mol.atoms) == 4 else ())
                    for k in (1, 2)]
        else:
            mols = [molecule(a), molecule(b)]
            draw = [lambda cc, p, mol=mol: molecules.lewis(cc, mol, at=p, bond=0.76) for mol in mols]
        assert [outer(v) for v in mols] == [n, m]
        for at, d, k in ((0.0, draw[0], n), (3.5, draw[1], m)):
            box = molecules._place(c, x + at, y, d).box
            c.text(((box[0] + box[2]) / 2, y - 1.45), str(k) + " electrons", color="muted")
        arrow(c, "resonance", (x + 2.35, y), 0.95, "accent" if good else WRONG, 1.1)
        (hook if good else cross)(c, x + 2.82, y + 0.55)
        c.text((x + 2.82, y - 0.45 if good else y - 0.72), words if len(words) < 12 else "", color="accent" if good else WRONG)
