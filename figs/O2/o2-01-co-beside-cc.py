"""O2, Chapter 1, fig:mov-co-cc. The length, the heat with hydrogen and the dipole moment of C=O and of C=C."""

from _o2 import page, tint
from _o2_01 import ink, say

from chb.figlib import FULL, figure

H = 2.2
RED, GREEN = "#BE123C", "#0F6868"
ROWS = (("length", "Å", 1.205, 1.339, 1.5, "{:.3f}"), ("heat with hydrogen", "kJ/mol", 55.5, 125.1, 140, "{:.1f}"), ("dipole moment", "D", 2.33, 0.0, 2.6, "{:.2f}"))


@figure("o2-01-co-beside-cc", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three pairs of bars for C=O and C=C. Length: 1.205 and 1.339 angstroms. Heat with hydrogen: 55.5 and 125.1 kilojoules for each mole. Dipole moment: 2.33 debye and zero.")
def pair(c):
    page(c, FULL, H)
    for k, (name, unit, co, cc, top, form) in enumerate(ROWS):
        x = 0.6 + 4.5 * k
        say(c, x + 1.65, 5.2, f"{name}, {unit}")
        c.segment((x, 0.95), (x + 3.3, 0.95), color="ink", width=0.8)
        for j, (value, colour, words) in enumerate(((co, RED, "C=O"), (cc, GREEN, "C=C"))):
            a, h = x + 0.35 + 1.5 * j, 3.3 * value / top
            if value:
                c.polygon([(a, 0.95), (a + 1.1, 0.95), (a + 1.1, 0.95 + h), (a, 0.95 + h)], color=colour, width=1.0, fill=tint(colour, 0.75 if j == 0 else 0.88))
            say(c, a + 0.55, 0.95 + h + 0.3, form.format(value) if value else "0")
            say(c, a + 0.55, 0.5, words)
