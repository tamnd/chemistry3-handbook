"""F4, Chapter 8, fig:chn-number-words. The first twelve chains, from methane to dodecane, one step for each carbon."""

from _f4_chain import CHAIN, COUNT, STEM, along, name_of, page
from _f4_skel import BOND

from chb.figlib import FULL, figure, molecules

TWELVE = tuple(molecules.structure(p) for p in (
    "structures/methane.yaml", "structures/ethane.yaml", "structures/propane.yaml", "structures/butane.yaml", "structures/pentane.yaml",
    "structures/hexane.yaml", "structures/heptane.yaml", "structures/octane.yaml", "structures/nonane.yaml", "structures/decane.yaml",
    "structures/undecane.yaml", "structures/dodecane.yaml"))
assert [name_of(m) for m in TWELVE] == [STEM[n] + "ane" for n in range(1, 13)]


@figure("f4-08-number-words", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Twelve rows, one for each chain. Methane has one carbon and is written CH4. Then come ethane, propane, butane, pentane, hexane, "
            "heptane, octane, nonane, decane, undecane and dodecane, each drawn as a zigzag with one carbon more than the row above. The "
            "stem of the first four names has another colour than the stem of the others.")
def number_words(c):
    page(c, FULL, 3.1)
    step, top = 0.595, 7.35
    for n, mol in enumerate(TWELVE, 1):
        y, colour = top - (n - 1) * step, COUNT if n <= 4 else CHAIN
        c.text((0.75, y), rf"\strut {n}", pos="left", color="mutedtext")
        c.text((1.1, y), rf"\strut \textbf{{{STEM[n]}}}ane",
               pos="right", gap=0, color=colour)
        if n == 1:
            c.text((3.5, y), r"\strut $\mathrm{CH_4}$", pos="right", gap=0)
        else:
            molecules.skeletal(c, along(mol, up=True), (3.6, y - 0.15), BOND)
        h = mol.counts["H"]
        assert h == 2 * n + 2
        if n > 1:
            c.text((12.0, y), rf"\strut $\mathrm{{C_{{{n}}}H_{{{h}}}}}$", pos="right", gap=0, color="mutedtext")
        else:
            c.text((12.0, y), r"\strut $\mathrm{CH_4}$", pos="right", gap=0, color="mutedtext")
