"""A2, Chapter 1, fig:clu-eight. Eight molecules with D = 4."""

from _a2 import CARBON, page
from _a2_01 import record
from _a2_evidence import suspect
from _a2_numbers import unsaturation

from chb.figlib import FULL, figure

H = 3.1
EIGHT = (("benzene", "benzene", "C6H6", 1), ("chlorobenzene", "chlorobenzene", "C6H5Cl", 1), ("aniline", "aniline", "C6H7N", 1), ("pyridine", "pyridine", "C5H5N", 0),
         ("carvone", "carvone", "C10H14O", 0), ("uracil", "uracil", "C4H4N2O2", 0), ("maltol", "maltol", "C6H6O3", 0), ("buta-1-3-diyne", "butadiyne", "C4H2", 0))
assert all(unsaturation(f) == 4 for _, _, f, _ in EIGHT)


@figure("a2-01-eight-of-four", size=(FULL, H), aspect="auto", kind="structure",
        alt="Eight cards with skeletal formulas. Benzene, chlorobenzene and aniline have a ring of benzene. Pyridine, carvone, uracil, maltol and butadiyne have none. Each molecule has "
            "four rings and extra bonds together.")
def eight(c):
    page(c, FULL, H)
    for k, (r, name, _, lit) in enumerate(EIGHT):
        x, y = 1.72 + 3.34 * (k % 4), 5.85 - 3.85 * (k // 4)
        suspect(c, record(r), x, y, 3.2, 3.7, name, bond=0.62, colour=CARBON if lit else "#6B7280", strong=bool(lit))
