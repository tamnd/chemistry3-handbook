"""P7, Chapter 9, fig:way-extra-salt-takes-the-field. Silver nitrate alone, and among a hundred times as much potassium nitrate."""

from _p7 import ANION, CATION, STRUT, page
from _p7_09 import MARK, crowd, water
from _p7_numbers import MOLAR

from chb.figlib import FULL, figure

AG, K, NO3 = MOLAR["Ag+"], MOLAR["K+"], MOLAR["NO3-"]
ALONE, AMONG = AG / (AG + NO3), AG / (AG + 100 * K + 101 * NO3)
FIELDS = (100 * K + 101 * NO3 + AG) / (AG + NO3)
assert round(100 * ALONE) == 47 and round(100 * AMONG, 2) == 0.43 and round(FIELDS) == 109


def silver(c, x, y, r=0.2):
    c.circle((x, y), r, color=CATION, width=0.8, fill=CATION, layer=MARK)
    c.text((x, y), r"$\mathrm{Ag}$", size="scriptsize", color="white")


def stranger(c, x, y, plus, r=0.13):
    ink = CATION if plus else ANION
    c.circle((x, y), r, color=ink, width=0.9, fill="white", layer=MARK)
    c.segment((x - 0.07, y), (x + 0.07, y), color=ink, width=0.8, layer=MARK)
    if plus:
        c.segment((x, y - 0.07), (x, y + 0.07), color=ink, width=0.8, layer=MARK)


@figure("p7-09-extra-salt-takes-the-field", size=(FULL, 3.0), kind="drawing",
        alt="Two pieces of solution. Left: a few silver ions and as many nitrate ions, with a long arrow for a strong field; silver carries 47 percent of the current. Right: "
            "the same few silver ions among many potassium and nitrate ions, with a very short arrow for the field; silver carries 0.4 percent.")
def extra(c):
    page(c, FULL, 3.0)
    for x0, many, arrow, words, head in ((0.4, 0, 4.6, "silver carries 47 percent", "silver nitrate only"), (6.95, 60, 0.45, "silver carries 0.4 percent", "with much potassium nitrate")):
        x1 = x0 + 6.1
        water(c, x0, 2.0, x1, 6.4)
        ag = crowd(4, x0 + 0.4, 2.4, x1 - 0.4, 6.0, 1.7, 8, lambda p: 1)
        rest = crowd(4 + many, x0 + 0.2, 2.2, x1 - 0.2, 6.2, 0.42, 4, lambda p: 1, taken=ag)
        for x, y in ag:
            silver(c, x, y)
        for n, (x, y) in enumerate(rest):
            stranger(c, x, y, n >= 4 and n % 2 == 0)
        c.text(((x0 + x1) / 2, 6.85), STRUT + head)
        c.arrow((x0 + 1.4, 1.45), (x0 + 1.4 + arrow, 1.45), color="ink", width=1.6)
        c.text((x0 + 0.05, 1.45), STRUT + "field", pos="right", gap=0)
        c.text(((x0 + x1) / 2, 0.75), STRUT + words)
    c.text((6.72, 0.2), STRUT + "ring: an ion that does not react; arrows not to scale", color="mutedtext")
