"""S13, Chapter 8, fig:men-hole-under-silicon. Zinc, arsenic, selenium and bromine with no gap, one gap and two gaps."""

from _s13 import page
from _s13_08 import CHLORIDE, FAMILY, OXIDE, no, slip, yes

from chb.figlib import FULL, figure

TOP = ("Mg", "Al", "Si", "P", "S", "Cl")
TRIES = (("no gap", 0), ("one gap", 1), ("two gaps", 2))


@figure("s13-08-hole-under-silicon", size=(FULL, 3.5), kind="drawing",
        alt="On top the row magnesium, aluminium, silicon, phosphorus, sulfur and chlorine with oxides and chlorides. Below, three tries with "
            "zinc, arsenic, selenium and bromine. With no gap arsenic is under aluminium, and arsenic, selenium and bromine each have a "
            "cross. With one gap all three have a cross again. With two gaps, under aluminium and under silicon, arsenic is under phosphorus, "
            "selenium under sulfur and bromine under chlorine, and all have a tick.")
def hole(c):
    page(c, FULL, 3.5)
    x = [2.0 + 1.9 * k for k in range(6)]
    c.text((0.1, 7.75), "above", pos="right", gap=0, size="footnotesize")
    for k, s in enumerate(TOP):
        slip(c, x[k], 6.75, s, low=OXIDE[s], extra=CHLORIDE[s], w=1.3, h=1.95, family=FAMILY[s])
    for j, (words, gap) in enumerate(TRIES):
        y = 4.6 - 2.1 * j
        c.segment((0.1, y + 1.78), (13.35, y + 1.78), color="light", width=0.8)
        c.text((0.1, y + 0.75), words, pos="right", gap=0, size="footnotesize")
        for k in range(1, gap + 1):
            slip(c, x[k], y, "?", w=1.3, h=1.5, dash="dashed")
        for s, place in (("Zn", 0), ("As", 1 + gap), ("Se", 2 + gap), ("Br", 3 + gap)):
            slip(c, x[place], y, s, low=OXIDE[s] or "BrCl", w=1.3, h=1.5, family=FAMILY[s])
            (yes if FAMILY[TOP[place]] == FAMILY[s] else no)(c, x[place] + 1.55, y + 0.75)
