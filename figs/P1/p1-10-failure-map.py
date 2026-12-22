"""P1, Chapter 10, fig:lew-failure-map. Where in the periodic table the rule of eight is good, and where to look out."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

GOOD, FEW, MANY, NO, FREE = "#CFE6E2", "#E9C9A8", "#CBBBE0", "#D9DBDF", "#FFFFFF"
KIND = {**dict.fromkeys(("H", "C", "N", "O", "F"), GOOD), **dict.fromkeys(("Be", "B", "Al"), FEW),
        **dict.fromkeys(("Si", "P", "S", "Cl", "Ge", "As", "Se", "Br", "Kr", "Sn", "Sb", "Te", "I", "Xe", "Pb", "Bi"), MANY),
        **dict.fromkeys(("He", "Ne", "Ar", "At", "Rn", "Mt", "Ds", "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og"), FREE)}


@figure("p1-10-failure-map", size=(FULL, 3.2), kind="periodic-table",
        alt="The periodic table in four colours. Hydrogen, carbon, nitrogen, oxygen and fluorine: the count is full nearly always. "
            "Beryllium, boron and aluminium: often too few. From silicon, phosphorus, sulfur and chlorine down, with krypton and "
            "xenon: sometimes drawn with more than eight. The metals: do not use the rule. White: no molecules, or too little is known.")
def failure(c):
    ch.ptable(c, colours={s: KIND.get(s, NO) for s in el.SYMBOLS})
    for i, (colour, text) in enumerate(((GOOD, "full count, nearly always"), (FEW, "often fewer than eight"), (MANY, "can be drawn with more than eight"), (NO, "metals: do not use the rule"))):
        y = -0.72 - 0.56 * i
        c.polygon([(3.2, y - 0.2), (3.7, y - 0.2), (3.7, y + 0.2), (3.2, y + 0.2)], fill=colour, width=0.9)
        c.text((3.85, y), text, pos="right")
