"""F4, Chapter 9, fig:grp-alcohols. Five alcohols, from one carbon to three groups."""

from _f4_groups import ending, has, marked, page

from chb.figlib import FULL, figure, molecules

ROW = ((has(molecules.structure("structures/methanol.yaml"), "alcohol"), 1.1, "ol", "a poison"),
       (has(molecules.structure("structures/ethanol.yaml"), "alcohol"), 3.35, "ol", "in wine"),
       (has(molecules.structure("structures/propan-1-ol.yaml"), "alcohol"), 5.95, "ol", "a solvent"),
       (has(molecules.structure("structures/propan-2-ol.yaml"), "alcohol"), 8.55, "ol", "in hand gel"),
       (has(molecules.structure("structures/glycerol.yaml"), "alcohol", "alcohol", "alcohol"), 11.65, "ol", "glycerol, in creams"))


@figure("f4-09-alcohol-row", size=(FULL, 1.45), aspect="auto", kind="structure",
        alt="Five skeletons in a row, each OH with a blue band: methanol, a poison; ethanol, in wine; propan-1-ol; "
            "propan-2-ol, in hand gel; and propane-1,2,3-triol, which is glycerol, in creams.")
def alcohol_row(c):
    page(c, FULL, 1.45)
    for mol, x, tail, say in ROW:
        marked(c, mol, (x, 2.55), bond=0.72, r=0.23)
        ending(c, (x, 1.0), mol.name if mol.name != "glycerol" else "propane-1,2,3-triol", tail, "alcohol")
        c.text((x, 0.45), rf"\strut {say}", color="mutedtext")
