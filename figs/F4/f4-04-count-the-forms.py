"""F4, Chapter 4, fig:cpx-count. The number of forms, counted by the program from all ways to put the ligands and all turns."""

from _f4_counts import OCTAHEDRON, SQUARE, forms
from _f4_tags import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("square", SQUARE, ("AAAA", "AAAB", "AABB", "AABC", "ABCD")),
        ("octahedron", OCTAHEDRON, ("AAAAAB", "AAAABB", "AAABBB", "AAAABC", "AABBCC")))


def written(ligands):
    parts = [x + (f"_{ligands.count(x)}" if ligands.count(x) > 1 else "") for x in sorted(set(ligands))]
    return rf"$\mathrm{{M{''.join(parts)}}}$"


@figure("f4-04-count-the-forms", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with two parts. Square: MA4 has 1 form, MA3B 1, MA2B2 2, MA2BC 2, MABCD 3. Octahedron: MA5B has 1 form, MA4B2 2, "
            "MA3B3 2, MA4BC 2, and MA2B2C2 6 with a star.")
def count_the_forms(c):
    page(c, FULL, 1.75)
    rows, left = [], []
    for name, places, kinds in ROWS:
        rows.append([written(k) for k in kinds])
        left += [name, "forms"]
        counts = [(forms(places, k), forms(places, k, mirrors=True)) for k in kinds]
        rows.append([f"{n}*" if n != m else str(n) for n, m in counts])
    assert rows[1] == ["1", "1", "2", "2", "3"] and rows[3] == ["1", "2", "2", "2", "6*"]
    t = Table(c, rows, left=left, widths=[2.0] * 5, height=0.82, at=(2.6, 3.85))
    for r in (1, 3):
        t.tint(row=r)
