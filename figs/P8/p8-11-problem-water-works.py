"""P8, Chapter 11, fig:dlv-water-works. Six jars with more and more of the clearing salt"""

from _p8_11 import MUD, WATER, page, tint, vessel, words

from chb.figlib import figure


@figure("p8-11-problem-water-works", size=(5.3, 2.3), kind="drawing",
     alt="Six jars in a row with doses of 0, 20, 60, 200, 600 and 6000 micromoles per litre. Jars 1, 2, 4 and 5 are brown. Jars 3 and 6 are clear with mud on their floor.")
def problem_water_works(c):
    page(c, 5.3, 2.3)
    for k, dose in enumerate((0, 20, 60, 200, 600, 6000)):
        x, clear = 0.55 + 2.12 * k, k in (2, 5)
        vessel(c, x, 1.25, 1.65, 3.4, 2.95, WATER if clear else MUD, 0.88 if clear else 0.45)
        if clear:
            c.polygon([(x, 1.25), (x + 1.65, 1.25), (x + 1.65, 1.72), (x, 1.78)], fill=tint(MUD, 0.25), color=MUD, width=0.6)
        words(c, x + 0.82, 5.1, f"{k + 1}")
        words(c, x + 0.82, 0.85, f"{dose}")
    words(c, 6.7, 0.35, "dose in µmol/L", size="small", colour="mutedtext")
