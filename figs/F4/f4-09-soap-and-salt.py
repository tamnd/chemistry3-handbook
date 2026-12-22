"""F4, Chapter 9, fig:grp-soap. Octadecanoic acid and sodium octadecanoate."""

from _f4_groups import KINDS, PLUS, ending, has, marked, page

from chb.figlib import FULL, figure, molecules

ROWS = ((has(molecules.structure("structures/stearic-acid.yaml"), "acid"), 4.0, "acid", "octadecanoic acid", "oic acid", "stearic acid, a waxy solid"),
        (has(molecules.structure("structures/octadecanoate.yaml"), "salt"), 1.5, "salt", "sodium octadecanoate", "oate", "sodium stearate, in soap"))
assert ROWS[0][0].formula == "C18H36O2" and ROWS[1][0].formula.startswith("C18H35O2")


@figure("f4-09-soap-and-salt", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Two long zigzags of eighteen carbons. The upper one ends in the acid group and is octadecanoic acid, or stearic "
            "acid, a waxy solid. The lower one ends in C=O and O with a minus sign, and a sodium ion with a plus sign stands "
            "beside it: sodium octadecanoate, or sodium stearate, in a bar of soap.")
def soap_and_salt(c):
    page(c, FULL, 2.0)
    for mol, y, kind, name, tail, old in ROWS:
        d = marked(c, mol, (6.0, y), bond=0.62, r=0.2)
        ending(c, (3.6, y - 0.95), name, tail, kind)
        c.text((8.9, y - 0.95), rf"\strut {old}", color="mutedtext")
    c.text((d.box[2] + 0.75, 1.55), r"\mathrm{Na^+}", color=PLUS, math=True)
