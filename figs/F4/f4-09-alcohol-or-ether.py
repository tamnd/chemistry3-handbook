"""F4, Chapter 9, fig:grp-alcohol-or-ether. Ethanol and methoxymethane: the same nine atoms in another order."""

from _f4_groups import KINDS, glow, has, marked, page
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules

PAIR = ((has(molecules.structure("structures/ethanol.yaml"), "alcohol"), "alcohol", "ethanol, an alcohol", "boils at 78 °C: a liquid"),
        (has(molecules.structure("structures/dimethyl-ether.yaml"), "ether"), "ether", "methoxymethane, an ether", "boils at −25 °C: a gas"))


@figure("f4-09-alcohol-or-ether", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two molecules with the formula C2H6O, each with all atoms as letters and as a skeleton. In ethanol the band "
            "covers O and H at the end of the chain. In methoxymethane the oxygen stands between two carbons. The first is a "
            "liquid at room temperature, the second a gas.")
def alcohol_or_ether(c):
    page(c, FULL, 2.0)
    assert PAIR[0][0].formula == PAIR[1][0].formula == "C2H6O"
    for k, (mol, kind, head, say) in enumerate(PAIR):
        x = 3.3 + 6.8 * k
        d = whole(c, mol, (x - 1.05, 2.85), 0.85)
        o = next(i + 1 for i, a in enumerate(mol.atoms) if a.symbol == "O")
        hydrogen = [n for n in d.mol.neighbours(o) if d.mol.atoms[n - 1].symbol == "H"]
        glow(c, d, [o, *hydrogen], KINDS[kind].colour, 0.27)
        marked(c, mol, (x + 1.95, 2.85), bond=0.85, r=0.24)
        c.text((x, 0.95), rf"\strut {head}", color=KINDS[kind].colour)
        c.text((x, 0.4), rf"\strut {say}", color="mutedtext")
    c.segment((6.73, 0.4), (6.73, 4.7), color="muted", width=0.6)
