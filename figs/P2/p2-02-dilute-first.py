"""P2, Chapter 2, fig:sol-dilute-first. The way of the vinegar in lab:sol-vinegar: a tenth, and then a quarter of that."""

from _p2_02 import ACID

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

IN_10 = 0.835 * 10.00                            # mmol in 10.00 mL, from the simulated titres of the lab
assert round(IN_10, 2) == 8.35 and round(IN_10 / 4, 2) == 2.09 and round(IN_10 / 4 / 0.1000, 1) == 20.9


@figure("p2-02-dilute-first", size=(FULL, 2.6), panels=3, kind="apparatus",
        alt="Three glasses. A bottle glass with vinegar, of which 10.00 mL are taken. A volumetric flask of 100.0 mL in which "
            "they are made up with water. A conical flask with 25.00 mL of the diluted vinegar, a quarter of it.")
def dilute_first(a, b, d):
    dark, thin = ACID, "#DDC48F"      # the vinegar, and the same ten times thinner
    ch.glass.beaker(a, (0, 0), 100, 60, dark)
    ch.glass.volumetric_flask(b, (0, 0), 100, 100, thin)
    ch.glass.conical_flask(d, (0, 0), 100, 25, thin)
    for c, one, two in ((a, "vinegar", "take 10.00 mL"), (b, "made up to 100.0 mL", "take 25.00 mL"), (d, "a quarter of 8.35 mmol", "2.09 mmol for one titre")):
        c.text((0, -0.9), one)
        c.text((0, -2.0), two, color="muted")
        c.view(-5.0, 5.0, -2.6, 14)
