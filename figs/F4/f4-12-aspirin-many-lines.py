"""F4, Chapter 12, fig:smi-many. Every walk through five molecules is made and written, and the different lines are counted."""

from _f4_12 import MARK, line, page, tint

from chb import molecule as mole
from chb.figlib import FULL, figure

FIVE = (("ethanol", "CCO", 4), ("acetic acid", "CC(=O)O", 12), ("toluene", "Cc1ccccc1", 12), ("paracetamol", "CC(=O)Nc1ccc(O)cc1", 72),
        ("aspirin", "CC(=O)Oc1ccccc1C(=O)O", 304))


def every_line(smiles):
    """All lines of a molecule with at most one ring: each start, each order of the ways at each fork, each way round the ring."""
    mol = mole.read(smiles)
    near = {a: mol.neighbours(a) for a in range(1, len(mol.atoms) + 1)}

    def sign(a, b):
        e = mol.bond(a, b)
        return "" if e.aromatic else {1: "", 2: "=", 3: "#"}[e.order]

    def walks(a, before, seen):
        """Each way to write what hangs on atom a: its text with a mark {a} for a ring number, the atoms met, the ring bonds."""
        def rest(seen, rings, parts):
            free = [b for b in near[a] if b not in seen]
            if not free:
                yield parts, seen, rings
                return
            for b in free:
                for text, met, more in walks(b, a, seen):
                    yield from rest(met, rings | more, [*parts, sign(a, b) + text])

        back = frozenset(frozenset((a, b)) for b in near[a] if b in seen and b != before)
        letter = mol.atoms[a - 1].symbol
        letter = letter.lower() if mol.atoms[a - 1].aromatic else letter
        for parts, met, rings in rest(seen | {a}, back, []):
            yield letter + f"{{{a}}}" + "".join(f"({p})" for p in parts[:-1]) + "".join(parts[-1:]), met, rings

    out = set()
    for start in near:
        for text, _, rings in walks(start, None, frozenset()):
            assert len(rings) <= 1
            ends = {a for r in rings for a in r}
            for a in near:
                text = text.replace(f"{{{a}}}", "1" if a in ends else "")
            out.add(text)
    return out


@figure("f4-12-aspirin-many-lines", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="Five rows of small squares, one square for each line. Ethanol has 4, acetic acid 12, toluene 12, paracetamol 72 and aspirin 304. The "
            "squares of aspirin fill a field four rows high and 76 wide.")
def many_lines(c):
    page(c, FULL, 2.15)
    y, d = 5.15, 0.098
    for name, smiles, count in FIVE:
        found = every_line(smiles)
        assert len(found) == count and smiles in found, (name, len(found))
        for t in found:
            assert mole.read(t).formula == mole.read(smiles).formula
        rows = 4
        c.label((0.1, y - 0.2), rf"\strut {name}", pos="right", math=False, gap=0)
        c.label((3.3, y - 0.2), rf"\strut {count}", pos="left", math=False, gap=0, color=MARK)
        for k in range(count):
            x0, y0 = 3.65 + (k // rows) * 1.22 * d, y - (k % rows) * 1.4 * d
            c.polygon([(x0, y0), (x0 + d, y0), (x0 + d, y0 - d), (x0, y0 - d)], fill=MARK, color=None)
        y -= 1.0
    c.rounded_rect(6.6, 2.75, 13.3, 5.45, 0.15, fill=tint(MARK, 0.92), color=None)
    c.label((6.8, 5.0), r"\strut three of the 304", pos="right", math=False, gap=0, color="mutedtext")
    for k, t in enumerate(("CC(=O)Oc1ccccc1C(=O)O", "O=C(O)c1c(OC(C)=O)cccc1", "c1c(OC(=O)C)c(ccc1)C(O)=O")):
        assert t in every_line(FIVE[-1][1]), t
        line(c, 6.95, 4.35 - 0.55 * k, t, pitch=0.235, plain=True)
