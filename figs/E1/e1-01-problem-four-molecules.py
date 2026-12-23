"""E1, Chapter 1, fig:soa-problem-four-molecules. Dodecane, the dodecyl sulfate ion, glycerol and an ion with a plus on its head."""

from _e1 import page
from _e1_01 import bubble_text

from chb.figlib import FULL, figure
from chb.figlib import molecules as mo

DODECANE = mo.structure("structures/dodecane.yaml")
SULFATE = mo.structure("structures/dodecyl-sulfate.yaml")
GLYCEROL = mo.structure("structures/glycerol.yaml")
AMMONIUM = mo.structure("structures/hexadecyltrimethylazanium.yaml")


@figure("e1-01-problem-four-molecules", size=(FULL, 2.5), kind="structure",
        alt="Four formulas with numbers. 1: a zigzag chain of 12 carbon atoms with nothing else. 2: a chain of 12 carbon atoms that ends in a sulfate "
            "group with a minus. 3: three carbon atoms with an OH on each. 4: a chain of 16 carbon atoms that ends in a nitrogen with a plus and three "
            "small groups.")
def four_molecules(c):
    page(c, FULL - 0.12, 2.35)
    for k, (mol, x, y) in enumerate(((DODECANE, 1.2, 5.1), (SULFATE, 1.2, 3.7), (GLYCEROL, 1.75, 2.15), (AMMONIUM, 1.2, 0.75))):
        bubble_text(c, (0.45, y + 0.1), str(k + 1))
        mo.skeletal(c, mol, at=(x, y), bond=0.52)
