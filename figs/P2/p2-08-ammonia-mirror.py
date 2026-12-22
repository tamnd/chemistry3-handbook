"""P2, Chapter 8, fig:pro-ammonia-mirror. Ethanoic acid and ammonia with 0.10 mol/L stand at equal distances from 7."""

from _p2_08 import ACID, BASE, ph, weak_h

from chb.figlib import FULL, figure

KB = 10 ** -(14 - 9.25)
SOUR, POH = ph(weak_h(0.10)), ph(weak_h(0.10, ka=KB))
assert round(SOUR, 2) == 2.88 and round(POH, 2) == 2.88 and round(14 - POH, 2) == 11.12


@figure("p2-08-ammonia-mirror", size=(FULL, 1.25), kind="graph",
        alt="A ruler of pH from 0 to 14. Ethanoic acid with 0.10 moles in a litre stands at 2.88, and ammonia of the same concentration at 11.12. "
            "Two arrows from 7 to the two marks have the same length, 4.12.")
def ammonia_mirror(c):
    unit, y = 20.0 / 14, 1.3
    c.segment((0, y), (14 * unit, y), width=1.0)
    for k in range(15):
        c.tick((k * unit, y), (0, 1), length=5, width=0.8)
        c.label((k * unit, y), str(k), pos="below", gap=5, size="footnotesize", tick=True)
    for p, name, word, colour in ((SOUR, "ethanoic acid", "2.88", ACID), (14 - POH, "ammonia", "11.12", BASE)):
        c.points([(p * unit, y)], color=colour, r=3.6)
        c.label((p * unit, y), word, pos="above", gap=6, color=colour)
        c.text((p * unit, 4.1), name, pos="center", color=colour)
        c.arrow((7 * unit, 3.1), (p * unit, 3.1), color=colour, width=1.0)
        c.label(((p + 7) / 2 * unit, 3.1), "4.12", pos="above", gap=2)
    c.segment((7 * unit, y), (7 * unit, 3.5), color="muted", width=0.8)
