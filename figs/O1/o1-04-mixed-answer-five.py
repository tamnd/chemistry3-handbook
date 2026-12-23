"""O1, Chapter 4, fig:psh-mix-five. The five molecules with the formula C7H6O2, a benzene ring and a C=O group."""

import csv
from pathlib import Path

from _o1_04 import page, put, words

from chb.figlib import FULL, figure, molecules

with open(Path(__file__).resolve().parents[2] / "data/O1/acids-o1/extract/problems.csv", encoding="utf-8") as f:
    VALUE = {r["acid"]: float(r["pKa"]) for r in csv.DictReader(f)}
FIVE = (("P", "benzoic-acid", "benzoic acid"), ("Q", "4-hydroxybenzaldehyde", "4-hydroxybenzaldehyde"),
        ("R", "2-hydroxybenzaldehyde", "2-hydroxybenzaldehyde"), ("in no bottle", "3-hydroxybenzaldehyde", "3-hydroxybenzaldehyde"),
        ("S", "phenyl-methanoate", "phenyl methanoate"))
assert [VALUE.get(n) for *_, n in FIVE] == [4.205, 7.61, 8.37, None, None]


@figure("o1-04-mixed-answer-five", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Five skeletal formulas with a benzene ring. P: COOH on the ring, 4.21. Q: CHO and OH at opposite corners, 7.61. R: CHO and OH at "
            "neighbour corners, 8.37. In no bottle: CHO and OH with one corner between them, no value. S: an ester of methanoic acid with the "
            "oxygen at the ring, no acid.")
def five(c):
    page(c, FULL, 3.1)
    for k, (letter, name, say) in enumerate(FIVE):
        x, y = (0.5 + 4.4 * k, 6.1) if k < 3 else (2.4 + 5.0 * (k - 3), 2.2)
        mol = molecules.structure(f"structures/{name}.yaml")
        d = put(c, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.62), x + 0.3, y)
        m = (d.box[0] + d.box[2]) / 2
        words(c, x, y + 1.45, letter, "accent", "right" if letter != "in no bottle" else "center")
        words(c, m, y - 1.35, say, "mutedtext", size="footnotesize")
        value = VALUE.get(say)
        words(c, m, y - 1.75, f"${value:.2f}$" if value else "no value" if k == 3 else "no acid")
