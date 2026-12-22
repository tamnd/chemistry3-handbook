"""F4, Chapter 4, fig:cpx-twelve. Twelve ligands with the atom that holds the metal."""

from _f4_ions import ion
from _f4_tags import MARK, page, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import Canvas

# the record, the name on its own, the name as a ligand, the atoms that hold (counted from 1 as in the record)
LIGANDS = (("chloride", "chloride", "chlorido", (1,)), ("bromide", "bromide", "bromido", (1,)),
           ("hydroxide", "hydroxide", "hydroxido", (1,)), ("cyanide", "cyanide", "cyanido", (1,)),
           ("nitrite", "nitrite", "nitrito", (2,)), ("carbonate", "carbonate", "carbonato", (1, 4)),
           ("oxalate", "oxalate", "oxalato", (1, 6)), ("water", "water", "aqua", (1,)),
           ("ammonia", "ammonia", "ammine", (1,)), ("carbon-monoxide", "carbon monoxide", "carbonyl", (1,)),
           ("nitrogen-monoxide", "nitrogen monoxide", "nitrosyl", (1,)),
           ("ethane-1-2-diamine", "the same name", "ethane-1,2-diamine", (1, 4)))
HOLDS = {"carbonate": "O", "oxalate": "O", "water": "O", "ammonia": "N", "carbon-monoxide": "C", "nitrogen-monoxide": "N",
         "cyanide": "C", "nitrite": "N", "hydroxide": "O", "ethane-1-2-diamine": "N", "chloride": "Cl", "bromide": "Br"}


@figure("f4-04-twelve-ligands", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Twelve Lewis structures with a coloured disc behind each atom that holds the metal. Ions: chlorido, bromido, hydroxido by "
            "oxygen, cyanido by carbon, nitrito by nitrogen, carbonato and oxalato by two oxygens. Molecules: aqua by "
            "oxygen, ammine by nitrogen, carbonyl by carbon, nitrosyl by nitrogen, and ethane-1,2-diamine by two nitrogens.")
def twelve_ligands(c):
    page(c, FULL, 3.6)
    for k, (name, alone, words, atoms) in enumerate(LIGANDS):
        x, y = 1.7 + 3.3 * (k % 4), 8.05 - 3.0 * (k // 4)
        up = 0.14 if name.startswith("ethane") else 0
        d = ion(Canvas(), name, x, y + up, bond=0.68)
        for a in atoms:
            assert d.mol.atoms[a - 1].symbol == HOLDS[name], name
            c.circle(tuple(d.atom(a)), 0.36, fill=tint(MARK, 0.72), color=tint(MARK, 0.72), width=0.4)
        ion(c, name, x, y + up, bond=0.68)
        c.text((x, y - 1.18), r"\strut " + words, color=MARK)
        c.text((x, y - 1.6), r"\strut " + alone, color="muted", size="small")
