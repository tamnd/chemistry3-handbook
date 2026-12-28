"""T4, Chapter 2, fig:fed-tree-of-ethene. The branches of ethene in the United States in 1997."""

from _t4_02 import ETHENE97, FULL, GLYCOL, PVC, STYRENE, band, figure, page, says, tree, words


@figure("t4-02-tree-of-ethene", size=(FULL, 3.4), kind="drawing",
        alt="A trunk of 21.9 million tonnes of ethene comes apart: polyethylene 12.2, dichloroethane 2.6, ethylene oxide 2.1, ethylbenzene 1.7 and everything else 3.3. Smaller branches go on to PVC, glycol and "
            "styrene with their uses.")
def views(c):
    page(c, FULL, 3.4)
    ys = [6.6, 4.35, 3.15, 2.0, 0.75]
    tree(c, "ethene", *ETHENE97, ys, y=4.4, x=(0.2, 2.1, 4.9), at=5.05, uses=("film, bottles, bags", "", "", "", "alcohol, vinegar, glues"))
    for ye, m, what, use in ((ys[1], PVC, "PVC", "pipes, floors"), (ys[2], GLYCOL, "glycol", "polyester, antifreeze"), (ys[3], STYRENE, "styrene", "foam cups, tyres")):
        band(c, (8.35, ye), (9.7, ye), 0.2 * m)
        words(c, 9.85, ye + 0.21, f"{what} {m:.1f}", pos="right")
        words(c, 9.85, ye - 0.21, use, pos="right", colour="mutedtext")
    says(c, 13.4, 8.3, "computed: million tonnes of ethene in each branch, USA 1997")
