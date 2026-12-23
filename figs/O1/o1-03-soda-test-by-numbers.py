"""O1, Chapter 3, fig:whe-soda. Ethanoic acid and phenol with the hydrogencarbonate ion."""

from _o1_03 import RIGHT, WRONG, molecules, page, put, tint, words
from _o1_numbers import PKA, constant

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLOURS = "real"
P = lambda n: PKA[n][0]
SODA = "carbon dioxide in water"
ROWS = [("ethanoic acid", "structures/acetic-acid.yaml", "about 40", "it bubbles", RIGHT, r"$\mathrm{CH_3COO^-}$"),
        ("phenol", "structures/phenol.yaml", r"$2\times10^{-4}$", "no bubbles", WRONG, r"$\mathrm{C_6H_5O^-}$")]
assert round(constant("ethanoic acid", SODA)) == 39 and round(constant("phenol", SODA) * 1e4, 1) == 2.3


@figure("o1-03-soda-test-by-numbers", size=(FULL, 2.8), kind="structure",
        alt="Two rows. Ethanoic acid with pKa 4.76 and the ion HCO3 minus give ethanoate, carbon dioxide and water, with 6.35 for the new acid and K about 40; a "
            "small tube beside it has bubbles. Phenol with 9.99 and the same ion: K is 2 times ten to the power of minus 4, and the tube has no bubbles.")
def soda(c):
    page(c, FULL, 2.8)
    for k, (name, path, value, result, col, ion) in enumerate(ROWS):
        y = 5.3 - 3.4 * k
        mol = molecules.structure(path)
        d = put(c, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.8), 0.4 if k == 0 else 0.3, y)
        words(c, (d.box[0] + d.box[2]) / 2, y - 1.35, f"${P(name):.2f}$", "mutedtext")
        words(c, 2.95, y, r"$+\ \ \mathrm{HCO_3^-}$")
        a, b = (3.95, 5.25)
        c.path([(a, y + 0.07), (b if k == 0 else b - 0.7, y + 0.07)], color="ink", width=1.3 if k == 0 else 0.7, arrow="->")
        c.path([(b, y - 0.07), (a if k else a + 0.7, y - 0.07)], color="ink", width=1.3 if k else 0.7, arrow="->")
        words(c, 5.45, y, ion[:-1] + r"\ +\ \mathrm{CO_2 + H_2O}$", "ink", "right")
        words(c, 7.9, y - 0.6, f"${P(SODA):.2f}$", "mutedtext")
        words(c, 4.6, y + 0.65, r"$K$ " + value if k == 0 else r"$K = 2\times10^{-4}$", col)
        x = 11.3
        c.polygon([(x - 0.42, y + 0.35), (x + 0.42, y + 0.35), (x + 0.42, y - 0.85), (x + 0.25, y - 1.1), (x - 0.25, y - 1.1), (x - 0.42, y - 0.85)],
                  fill=tint("#0F6868", 0.82), color=None, layer=FILL)
        c.path([(x - 0.42, y + 1.0), (x - 0.42, y - 0.85), (x - 0.25, y - 1.1), (x + 0.25, y - 1.1), (x + 0.42, y - 0.85), (x + 0.42, y + 1.0)], color="ink", width=1.0)
        if k == 0:
            for dx, dy, r in ((-0.2, -0.75, 0.05), (0.12, -0.55, 0.07), (-0.08, -0.25, 0.08), (0.22, -0.05, 0.07), (-0.24, 0.1, 0.08), (0.05, 0.25, 0.09),
                              (0.25, 0.42, 0.08), (-0.12, 0.45, 0.08), (0.08, 0.62, 0.07)):
                c.circle((x + dx, y + dy), r, fill="white", color="muted", width=0.6)
        words(c, x, y - 1.45, result, col)
