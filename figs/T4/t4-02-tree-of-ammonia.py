"""T4, Chapter 2, fig:fed-tree-of-ammonia. The branches of ammonia in the United States in 1997."""

from _t4_02 import AMMONIA97, FULL, figure, page, says, tree


@figure("t4-02-tree-of-ammonia", size=(FULL, 2.95), kind="drawing",
        alt="A trunk of 12.9 million tonnes of ammonia comes apart: urea 3.0, ammonium phosphates 2.2, nitric acid 1.7, ammonium sulfate 0.5 and everything else 5.5, a part of which goes into the soil as it is.")
def views(c):
    page(c, FULL, 2.95)
    tree(c, "ammonia", *AMMONIA97, [6.15, 4.9, 3.85, 2.8, 1.3], scale=0.25, y=3.7, x=(0.3, 2.6, 6.0), at=6.2,
         uses=("fertilizer, glue for boards", "fertilizer", "fertilizer, nylon, dyes", "fertilizer", "ammonia straight into the soil, and more"))
    says(c, 13.4, 7.15, "computed: million tonnes of ammonia in each branch, USA 1997")
