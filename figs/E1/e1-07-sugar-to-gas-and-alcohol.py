"""E1, Chapter 7, fig:bak-sugar-to-gas-and-alcohol. One molecule of glucose, two of alcohol and two of carbon dioxide."""

from _e1_07 import page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import molecules as mo

H = 2.36
ch.conserved({"C6H12O6": 1}, {"C2H6O": 2, "CO2": 2})


@figure("e1-07-sugar-to-gas-and-alcohol", size=(FULL, H), kind="structure",
        alt="Structures. On the left the ring of glucose with its six carbon atoms. An arrow with the word yeast leads to two molecules of ethanol, each with two carbon "
            "atoms, and two molecules of carbon dioxide, each with one.")
def sugar_to_gas(c):
    page(c, FULL, H, 0.08)
    mo.skeletal(c, mo.structure("structures/alpha-d-glucose.yaml"), at=(1.45, 2.6), bond=0.9, letters="all")
    mo.reaction_arrow(c, (5.9, 3.5), "->", length=1.3, above="yeast")
    for y in (5.0, 3.5):
        mo.skeletal(c, mo.structure("structures/ethanol.yaml"), at=(8.0, y - 0.1), bond=0.9, letters="all")
    for y in (2.2, 1.2):
        mo.lewis(c, mo.structure("structures/carbon-dioxide.yaml"), at=(8.0, y))
    for x, y, words in ((2.9, 0.35, "glucose: 6 C"), (10.35, 4.2, "alcohol: 2 C"), (10.35, 1.7, "carbon dioxide: 1 C")):
        c.text((x, y), words, color="mutedtext", pos="center" if x < 5 else "right", gap=0)
