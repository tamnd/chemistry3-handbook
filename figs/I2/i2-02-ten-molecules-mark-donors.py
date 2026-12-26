"""I2, Chapter 2, fig:lig-ten. Ten molecules and ions with their lone pairs, and the usual donor atoms on coloured discs."""

from _i2_02 import discs, molecule, page, panel, put

from chb.figlib import FULL, figure

# record, name, middle, donor atoms, turn, lewis
UPPER = (("water", (1,), 0, 0.95), ("hydroxide", (1,), 0, 0.95), ("chloride", (1,), 0, 0.95), ("ammonia", (1,), 0, 0.95), ("pyridine", (4,), 120, 1.0),
         ("cyanide", (1,), 0, 1.0), ("ethanoate", (3, 4), 0, 1.0))


@figure("i2-02-ten-molecules-mark-donors", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Ten molecules and ions with their lone pairs. Upper row: water, hydroxide, chloride, ammonia, pyridine, cyanide and ethanoate. The donor "
            "atoms stand on coloured discs: O, O, Cl, N, N, the carbon of cyanide, and both oxygen atoms of ethanoate. Lower row: methane without a "
            "pair, pyrrole whose nitrogen pair belongs to the ring, and acetamide, where the oxygen and not the nitrogen is marked.")
def ten_molecules_mark_donors(c):
    page(c, FULL, 3.1)
    x = 0.1
    for name, atoms, turn, _ in UPPER:
        wide = {"pyridine": 2.1, "cyanide": 1.85, "ethanoate": 2.36}.get(name, 1.55)
        panel(c, x, 4.25, x + wide, 7.7)
        mol = molecule(name)
        d = put(c, mol, (x + wide / 2, 6.1), bond=0.7, turn=turn, pairs="all")
        discs(c, d, atoms, 0.21)
        c.text((x + wide / 2, 4.62), r"\strut " + name, gap=0)
        x += wide + 0.1233
    assert abs(x - 13.4733) < 0.01, x
    for k, (name, atoms, words) in enumerate((("methane", (), "no pair at all"), ("pyrrole", (), "the pair works for the ring"),
                                              ("acetamide", (4,), "the pair of N is half away"))):
        x0 = 0.1 + 4.46 * k
        panel(c, x0, 0.15, x0 + 4.33, 4.05)
        d = put(c, molecule(name), (x0 + 2.16, 2.55), bond=0.78, turn=90 if name == "pyrrole" else 0, pairs="all")
        discs(c, d, atoms, 0.21)
        c.text((x0 + 2.16, 1.02), r"\strut " + name, gap=0)
        c.text((x0 + 2.16, 0.55), r"\strut " + words, gap=0, color="mutedtext")
