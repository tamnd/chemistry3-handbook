"""T3, Chapter 4, fig:svt-look-here. The box with the solvent as a loop."""

from _t3 import GONE, ROUND, page, process, ruler, says, words

from chb.figlib import figure


@figure("t3-04-look-here-first", size=(5.3, 3.4), kind="drawing",
     alt="A box called process. From the left reagents, 2.5 kg, come in. To the right one kilogram of product leaves. Over the top a line with a double head goes round, solvent, 18 of 20 kg come back. Below lies a heap of 3.5 kg, 1.5 from the reagents and 2 of lost solvent. A mark says look here first at the loop.")
def look(c):
    page(c, 5.3, 3.4)
    out = process(c, 6.2, 5.1, "process", w=2.8, h=1.4, goes_in=["reagents 2.5 kg", "new solvent 2 kg"], product="product 1 kg", waste=3.5, one=0.25, a=0.36, back="solvent, 18 of 20 kg come back", base=7, reach=1.6)
    left, right, top, floor = out["heap"]
    words(c, right + 0.3, floor + 0.75, "reagents, 1.5 kg", pos="right", colour=GONE)
    words(c, right + 0.3, floor + 0.3, "solvent, 2 kg", pos="right", colour=GONE)
    words(c, 11.4, 7.6, "look here first", colour=ROUND)
    c.arrow((10.15, 7.5), (8.45, 6.95), color=ROUND, width=1.1)
    ruler(c, 0.4, 0.4, "250 g", 0.36)
    says(c, 13.2, 0.5, "our round numbers")
