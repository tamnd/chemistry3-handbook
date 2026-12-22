"""F4, Chapter 11, fig:han-nine-pairs. The nine substances of the study of 2004 on one ring, without wedges."""

import csv

from _f4_11 import centres, note, page
from _f4_skel import skeleton

from chb import molecule as mole
from chb.figlib import FULL, figure

COLOURS = "real"
H = 0.866
RING = {1: (0.0, 1.0), 2: (H, 0.5), 3: (H, -0.5), 4: (0.0, -1.0), 5: (-H, -0.5), 6: (-H, 0.5)}
# the group C(CH3)=CH2 at ring atom 4 is the same in all nine: the last three corners
BELOW = [(0.0, -2.0), (-H, -2.5), (H, -2.5)]
TOP, BESIDE = (0.0, 2.0), (2 * H, 1.0)
# the lines of SMILES, with the atoms in the order of `corners`
NINE = {"limonene": "CC1=CCC(C(C)=C)CC1", "carvone": "CC1C(=O)CC(C(C)=C)CC=1",
        "dihydrocarvone": "CC1C(=O)CC(C(C)=C)CC1", "dihydrocarveol": "CC1C(O)CC(C(C)=C)CC1",
        "dihydrocarvyl acetate": "CC1C(OC(C)=O)CC(C(C)=C)CC1", "perillyl alcohol": "C(O)C1=CCC(C(C)=C)CC1",
        "perillaldehyde": "C(=O)C1=CCC(C(C)=C)CC1", "isopulegol": "CC1CC(O)C(C(C)=C)CC1",
        "limonene oxide": "CC12C(O1)CC(C(C)=C)CC2"}


def corners(name):
    a, b = [TOP, RING[1], RING[2]], [RING[3], RING[4], *BELOW, RING[5], RING[6]]
    if name == "limonene":
        return a + b
    if name in ("carvone", "dihydrocarvone", "dihydrocarveol"):
        return [*a, BESIDE, *b]
    if name == "dihydrocarvyl acetate":
        return [*a, BESIDE, (3 * H, 0.5), (4 * H, 1.0), (3 * H, -0.5), *b]
    if name in ("perillyl alcohol", "perillaldehyde"):
        return [TOP, (H, 2.5), RING[1], RING[2], *b]
    if name == "isopulegol":
        return [*a, RING[3], (2 * H, -1.0), RING[4], *BELOW, RING[5], RING[6]]
    return [*a, (H, 1.5), *b]


with open("data/F4/odour-pairs/extract/skeletons.csv", newline="", encoding="utf-8") as f:
    TABLE = {r["pair"]: r for r in csv.DictReader(f)}
with open("data/F4/odour-pairs/extract/pairs.csv", newline="", encoding="utf-8") as f:
    assert [r["pair"] for r in csv.DictReader(f) if r["study"] == "laska2004"] == list(NINE)


@figure("f4-11-nine-pairs", size=(FULL, 3.4), aspect="auto", kind="structure",
        alt="Nine skeletons with the same ring and the group C(CH3)=CH2 below it. 1 limonene, 2 carvone, 3 dihydrocarvone, 4 dihydrocarveol, "
            "5 dihydrocarvyl acetate, 6 perillyl alcohol, 7 perillaldehyde, 8 isopulegol, 9 limonene oxide. All but 6 and 7 have CH3 at the "
            "top of the ring. 2 to 5 and 9 have oxygen at the corner to the right of the top, 8 at the corner below that.")
def nine_pairs(c):
    page(c, FULL, 3.4)
    for k, (name, smiles) in enumerate(NINE.items()):
        mol, want = mole.read(smiles), mole.read(TABLE[name]["smiles"])
        assert mol.formula == want.formula and len(mol.atoms) == len(corners(name)), name
        assert len(centres(mol)) == int(TABLE[name]["centres"]), (name, centres(mol))
        mol.xy = corners(name)
        row, col = divmod(k, 5)
        x = (1.05, 3.4, 5.95, 8.6, 11.45)[col] if row == 0 else 2.0 + 3.1 * col
        y = 6.55 - 4.35 * row
        skeleton(c, mol, (x, y), 0.55)
        note(c, (x, y - 1.95), rf"\textbf{{{k + 1}}} {name}", "ink")
