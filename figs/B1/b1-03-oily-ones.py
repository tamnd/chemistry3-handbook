"""B1, Chapter 3, fig:ami-oily. The eight oily side chains from small to large, with a bar for the volume."""

from _b1 import GROUPS, STRUT, page, tint
from _b1_03 import ORDER, VOLUME, WORDS, amino, bar
from _b1_numbers import GROUP

from chb.figlib import FULL, figure

NAMES = sorted((n for n in ORDER if GROUP[n] == "oily"), key=lambda n: (VOLUME[n], n != "Leu"))
LONG = 2.2 / 0.163                                         # cm for 1 nm³: the bar of the largest is 2.2 cm long
SHIFT = {"Phe": -0.75, "Trp": -0.8, "Pro": 0.4, "Leu": -0.3, "Met": -0.55, "Ile": -0.2}


@figure("b1-03-oily-ones", size=(FULL, 3.15), kind="structure",
        alt="The eight oily side chains in two rows, from small to large: alanine, proline, valine, leucine, isoleucine, methionine, "
            "phenylalanine and tryptophan. A dark dot marks the alpha carbon. Under each name a bar gives the volume of the part in a chain, "
            "from 0.067 cubic nanometres for alanine to 0.163 for tryptophan.")
def draw(c):
    page(c, FULL, 3.15)
    assert len(NAMES) == 8 and NAMES[0] == "Ala" and NAMES[-1] == "Trp"
    for k, n in enumerate(NAMES):
        x, y = 1.45 + 3.3 * (k % 4), 5.6 if k < 4 else 1.4
        amino(c, n, x + SHIFT.get(n, 0), y, b=0.6, common=False, width=1.2)
        c.text((x, y - 0.42), STRUT + WORDS[n])
        w = VOLUME[n] / 1000 * LONG
        bar(c, x - 1.1, y - 1.0, w, 0.22, GROUPS["oily"], tint(GROUPS["oily"], 0.55))
        c.text((x - 1.1 + w, y - 0.89), f"{VOLUME[n] / 1000:.3f}", pos="right", color="mutedtext", gap=3)
