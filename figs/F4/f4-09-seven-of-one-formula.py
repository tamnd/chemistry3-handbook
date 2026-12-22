"""F4, Chapter 9, fig:grp-seven. The seven molecules C4H10O, sorted by group."""

from _f4_groups import GREY, KINDS, ending, has, marked, page

from chb.figlib import FULL, figure, molecules

ALCOHOLS = tuple(has(molecules.structure(f), "alcohol") for f in (
    "structures/butan-1-ol.yaml", "structures/butan-2-ol.yaml", "structures/2-methylpropan-1-ol.yaml",
    "structures/2-methylpropan-2-ol.yaml"))
ETHERS = tuple(has(molecules.structure(f), "ether") for f in (
    "structures/1-methoxypropane.yaml", "structures/2-methoxypropane.yaml", "structures/ethoxyethane.yaml"))


@figure("f4-09-seven-of-one-formula", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Two rows of skeletons. Above, four alcohols: butan-1-ol, butan-2-ol, 2-methylpropan-1-ol and "
            "2-methylpropan-2-ol, each OH with a blue band. Below, three ethers: 1-methoxypropane, 2-methoxypropane and "
            "ethoxyethane, each O with a grey band.")
def seven_of_one_formula(c):
    page(c, FULL, 2.75)
    assert len({m.smiles for m in ALCOHOLS + ETHERS}) == 7 and {m.formula for m in ALCOHOLS + ETHERS} == {"C4H10O"}
    c.text((0.15, 6.55), r"\strut four alcohols", color=KINDS["alcohol"].colour, pos="right")
    for k, mol in enumerate(ALCOHOLS):
        x = 1.75 + 3.33 * k
        marked(c, mol, (x, 5.35), bond=0.72, r=0.22)
        ending(c, (x, 3.95), mol.name, "ol", "alcohol")
    c.segment((0.15, 3.45), (13.3, 3.45), color="muted", width=0.6)
    c.text((0.15, 3.05), r"\strut three ethers", color=GREY, pos="right")
    for k, mol in enumerate(ETHERS):
        x = 2.5 + 4.25 * k
        marked(c, mol, (x, 1.85), bond=0.72, r=0.22)
        c.text((x, 0.45), rf"\strut {mol.name}")
