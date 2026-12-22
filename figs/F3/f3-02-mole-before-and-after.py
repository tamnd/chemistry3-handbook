"""F3, Chapter 2, fig:usi-mole-before-and-after. Twelve grams of carbon-12 and the number of its atoms, before and since 2019."""

from _f3_02 import GOOD, POINT, lock, tint

from chb.figlib import FULL, figure

ROWS = ((1.9, "before 2019", "12 g", "602,214,085,700,000,000,000,000 atoms", True),
        (0, "since 2019", "12.000 000 013 g", "602,214,076,000,000,000,000,000 atoms", False))
assert f"{6.022140857e23:.9e}" == "6.022140857e+23" and "602,214,085,7" in ROWS[0][3] and "602,214,076,0" in ROWS[1][3]


@figure("f3-02-mole-before-and-after", size=(FULL, 1.5), kind="drawing",
        alt="Two rows with a mass at the left and a number of atoms at the right, joined by the word are. Before 2019 the mass, 12 grams, "
            "has the lock, and the number 602,214,085,700,000,000,000,000 is measured. Since 2019 the number "
            "602,214,076,000,000,000,000,000 has the lock, and the mass, 12.000 000 013 grams, is measured.")
def mole_before_and_after(c):
    for y, when, mass, atoms, mass_exact in ROWS:
        c.text((-0.3, y), when, pos="left", gap=0)
        for a, b, words, ok in ((0, 5.0, mass, mass_exact), (6.4, 16.8, atoms, not mass_exact)):
            colour = GOOD if ok else POINT
            c.rounded_rect(a, y - 0.55, b, y + 0.55, 0.12, color=colour, width=0.9, fill=tint(colour, 0.82) if ok else "white",
                           dash="solid" if ok else "dashed")
            c.text(((a + b) / 2 + (0.3 if ok else 0), y), words, pos="center", color=colour)
            if ok:
                lock(c, a + 0.45, y - 0.05, colour)
        c.text((5.7, y), "are", pos="center")
