"""Q1, Chapter 11, fig:pic-table-of-weights. The weights on the corners for four functions at 1.4 bohr."""

from _q1_11 import FIRST, FULL, GREY, H2, INK, MIXED, SECOND, ev, figure, page, row, sheet, text, tint

H = 3.5
R = 1.4
C = row("curves", "R_bohr", "1.4")
ZO, ZA, ZM, LAM = (float(C[k]) for k in ("zeta_orbitals", "zeta_atoms", "zeta_mixed", "ionic_over_covalent_size"))
ZU = H2.lowest(lambda z: H2.orbitals(R, z, -1), 0.4, 2.0)
ROWS = ((("both in", "one orbital"), FIRST, (1, 1, 1, 1), H2.same_half(R, ZO, 1, 1), ev(H2.orbitals(R, ZO))),
        (("one at", "each atom"), SECOND, (0, 0, 1, 1), H2.same_half(R, ZA, 1, 0), ev(H2.atoms(R, ZA))),
        (("the best", "mixture"), MIXED, (LAM, LAM, 1, 1), H2.same_half(R, ZM, 1, LAM), ev(H2.mix(R, ZM))),
        (("both in the", "difference"), "#4B5563", (1, 1, -1, -1), H2.same_half(R, ZU, -1, 1), ev(H2.orbitals(R, ZU, -1))))
assert [round(100 * r[3]) for r in ROWS] == [50, 36, 41, 50] and [round(r[4], 2) for r in ROWS[:3]] == [-3.49, -3.78, -4.02]


def number(w):
    return f"{w:.2f}" if 0 < abs(w) < 1 else f"${w:.0f}$"


@figure("q1-11-small-table-of-weights", size=(FULL, H), kind="drawing",
        alt="A table with four rows. Both in one orbital: weights 1, 1, 1 and 1, both electrons in the same half in 50 percent, energy minus 3.49 electronvolts. One at each atom: 0, 0, 1, 1, 36 percent, minus 3.78. The best mixture: 0.26, 0.26, 1, 1, 41 percent, minus 4.02. Both in the difference: 1, 1, minus 1, minus 1, 50 percent, and an energy far above zero.")
def table(c):
    page(c, FULL, H)
    x = (0.1, 2.6, 4.3, 5.75, 7.2, 8.65, 10.1, 11.7, 13.35)
    h, top, head = 1.62, 8.5, 1.35
    c.path([(x[0], top - head), (x[-1], top - head), (x[-1], top), (x[0], top)], closed=True, color=None, fill="#EEF2F7", layer=0)
    heads = (("function",), ("sheet",), ("AA",), ("BB",), ("AB",), ("BA",), ("same half,", r"\%"), ("energy,", "eV"))
    for i, words in enumerate(heads):
        for j, w in enumerate(words):
            text(c, (x[i] + x[i + 1]) / 2, top - head / 2 + 0.2 * (len(words) - 1) - 0.42 * j, w, gap=0)
    for a, b, name in ((2, 4, "ionic"), (4, 6, "covalent")):
        text(c, (x[a] + x[b]) / 2, top - 0.25, name, GREY, gap=0)
    for k, (names, col, w, same, e) in enumerate(ROWS):
        y = top - head - h * (k + 1)
        if k == 2:
            c.path([(x[0], y), (x[-1], y), (x[-1], y + h), (x[0], y + h)], closed=True, color=None, fill=tint(MIXED, 0.9), layer=0)
        for j, n in enumerate(names):
            text(c, x[0] + 0.12, y + h / 2 + 0.2 - 0.4 * j, n, col, "right", gap=0)
        sheet(c, (x[1] + x[2]) / 2 - 0.62, y + 0.19, 1.24, w, names=False)
        cells = [number(v) for v in w] + [f"{100 * same:.0f}", f"${'+' if e > 0 else '-'}{abs(e):.{1 if e > 0 else 2}f}$"]
        for i, words in enumerate(cells):
            text(c, (x[i + 2] + x[i + 3]) / 2, y + h / 2, words, INK, gap=0, size="small")
    for k in range(5):
        y = top - head - h * k
        c.segment((x[0], y), (x[-1], y), color="light", width=0.8)
