"""Q2, Chapter 2, fig:lev-recipes. LDA, PBE, B3LYP and wB97X-V: what goes in."""
from _q2_02 import FULL, HYBRID, SLOPE, figure, page, printed


@figure("q2-02-four-recipes", size=(FULL, 1.55), kind="drawing",
        alt="A table with four lines. LDA looks at the density, takes nothing from HF and has no constant fitted to molecules. PBE looks also at the slope, takes nothing from HF, no fitted constant. "
            "B3LYP takes 20 percent of the exchange from HF and has three constants. wB97X-V takes a small share near an electron and all of it far away, looks at two places at once, and has ten constants.")
def recipes(c):
    page(c, FULL, 1.55)
    body = [("LDA", "the density", "nothing", "0"), ("PBE", "density and slope", "nothing", "0"), ("B3LYP", "density and slope", "20 percent", "3"),
            ("ωB97X-V", "density, slope, two places at once", "a little near, all of it far", "10")]
    printed(c, 0.05, 3.8, (1.95, 5.6, 4.3, 1.45), ("name", "looks at", "exchange from HF", "fitted"), body, step=0.7, colours=(SLOPE, SLOPE, HYBRID, HYBRID), left=(0, 1, 2))
