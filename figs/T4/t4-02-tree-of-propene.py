"""T4, Chapter 2, fig:fed-tree-of-propene. The branches of propene in the United States in 1997."""

from _t4_02 import FULL, PROPENE97, figure, page, says, tree


@figure("t4-02-tree-of-propene", size=(FULL, 3.1), kind="drawing",
        alt="A trunk of 13.0 million tonnes of propene comes apart: polypropylene 6.0, propylene oxide 1.3, acrylonitrile 1.2, cumene 0.9, propan-2-ol 0.4 and everything else 3.2. The uses stand behind each "
            "branch.")
def views(c):
    page(c, FULL, 3.1)
    tree(c, "propene", *PROPENE97, [6.4, 4.95, 4.0, 3.05, 2.1, 0.85], scale=0.25, y=3.9, x=(0.3, 2.6, 6.0), at=6.2,
         uses=("food tubs, ropes, carpets", "soft foam for sofas", "acrylic wool", "phenol and propanone, for glues", "rubbing alcohol, solvent", ""))
    says(c, 13.4, 7.55, "computed: million tonnes of propene in each branch, USA 1997")
