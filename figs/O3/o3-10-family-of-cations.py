"""O3, Chapter 10, fig:may-family. Six diphenylmethyl cations with their E, from hot to calm."""

from _o3_10 import CATIONS, OUT, molecules, num, page, record, tint, words

from chb.figlib import FULL, figure

H = 2.9
IONS = ("diphenylmethyl-cation", "bis-4-methylphenyl-methyl-cation", "bis-4-methoxyphenyl-methyl-cation", "bis-dihydrobenzofuranyl-methyl-cation",
        "bis-4-diphenylaminophenyl-methyl-cation", "bis-4-morpholinophenyl-methyl-cation")
PLACE = ((1.75, 5.05), (4.6, 5.05), (7.85, 5.05), (11.6, 5.05), (3.7, 1.25), (9.75, 1.25))


@figure("o3-10-family-of-cations", size=(FULL, H), kind="structure",
        alt="Six cations, each with a carbon atom with a plus between two rings. The groups at the far ends of the rings are H, CH3, OCH3, an oxygen atom in a small ring, "
            "a nitrogen atom with two phenyl groups, and a morpholine ring. The numbers E are 5.47, 3.63, 0, -1.36, -4.72 and -5.53.")
def family(c):
    page(c, FULL, H)
    for name, e, (x, y) in zip(IONS, CATIONS, PLACE, strict=True):
        mol = record(name)
        bond = 0.41
        low = min(p[1] for p in mol.xy)
        first = mol.xy[0]
        molecules.skeletal(c, mol, (x + bond * first[0], y + bond * (first[1] - low)), bond=bond)
        words(c, x, y - 0.62, "$E = " + num(e)[1:], OUT)
    c.arrow((0.3, 7.2), (0.3, 0.3), color=tint(OUT, 0.3), width=1.6)
