"""F2, Chapter 10, fig:mel-urea-cinnamic. The two molecules of the example."""

from chb.figlib import WIDE, figure, molecules

UREA, CINNAMIC = molecules.structure("structures/urea.yaml"), molecules.structure("structures/cinnamic-acid.yaml")


@figure("f2-10-urea-and-cinnamic", size=(WIDE, 1.7), panels=2, kind="structure",
        alt="Two line formulas. Urea has one carbon atom with a double bond to oxygen and two NH2 groups. Cinnamic acid has a ring of six carbon atoms, then a double bond between two "
            "carbon atoms, then a COOH group.")
def two(a, b):
    for c, mol, name in ((a, UREA, "urea, 60.06 g/mol"), (b, CINNAMIC, "cinnamic acid, 148.16 g/mol")):
        molecules.skeletal(c, mol)
        c.caption = name
