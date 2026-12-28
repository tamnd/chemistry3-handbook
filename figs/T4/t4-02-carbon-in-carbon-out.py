"""T4, Chapter 2, fig:fed-carbon-in-carbon-out. Where the carbon goes when the carriers are made: into the substances and into the air."""

from _t4_02 import CARBON, ENERGY, FULL, band, figure, page, says, split, words


@figure("t4-02-carbon-in-carbon-out", size=(FULL, 2.6), kind="drawing",
        alt="A trunk of 665 million tonnes of carbon in one year comes apart: 392 million tonnes, 59 percent, stay in the carriers, and 273 million tonnes, 41 percent, leave as carbon dioxide on the day of making.")
def views(c):
    page(c, FULL, 2.6)
    stuff, smoke = CARBON
    k = 3.2 / (stuff + smoke)
    band(c, (0.4, 3.2), (3.4, 3.2), 3.2, colour="#374151", k=0.3)
    words(c, 1.9, 3.2, ["carbon that goes", "into the plants", f"{stuff + smoke:.0f}"], colour="#FFFFFF")
    split(c, 3.4, 3.2, k, (stuff, smoke), 7.4, (4.55, 1.45), colours=["#374151", ENERGY], ks=[0.5, 0.55])
    words(c, 7.65, 4.55, [f"in the carriers: {stuff:.0f}", f"{100 * stuff / (stuff + smoke):.0f} \\% of the carbon"], pos="right")
    words(c, 7.65, 1.45, [f"in carbon dioxide: {smoke:.0f}", f"{100 * smoke / (stuff + smoke):.0f} \\%, on the day of making"], pos="right")
    says(c, 13.4, 6.2, "computed: million tonnes of carbon in one year")
