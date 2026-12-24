"""T1, Chapter 9, Section 2. The water of the smoke as a vapour, and as drops."""

from _t1_09 import ENERGY, FULL, PALE, SMOKE, WATER, arrow, figure, math, page, panel, words

from chb.figlib import particles as pt

H = 2.6


@figure("t1-09-two-ends-of-the-water", size=(FULL, H), kind="particles",
        alt="Two halves with the same smoke: one carbon dioxide, two water molecules for each, and nitrogen. On the left, at 150 degrees Celsius, all eight water molecules fly on their own, and the words say lower heating value. On the right, at 30 degrees, six of the eight water molecules sit close together in a drop, wavy red arrows leave the drop, and the words say higher heating value.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.6, 6.5, "the smoke leaves hot")
    panel(c, 6.85, 0.1, 13.35, 6.5, "the smoke leaves cool")
    gas = (("CO2", 0.9, 4.9, 20), ("CO2", 4.3, 1.9, -30), ("CO2", 5.5, 4.9, 60), ("CO2", 1.0, 1.75, 100), ("N2", 2.2, 5.3, 10), ("N2", 3.3, 2.1, 80), ("N2", 5.8, 3.3, 40), ("N2", 0.75, 3.3, -40), ("N2", 3.9, 5.3, 120), ("N2", 5.6, 1.7, 0))
    water = ((1.7, 4.2), (3.0, 4.6), (4.5, 4.3), (1.9, 2.7), (3.3, 3.4), (4.7, 3.0), (2.2, 1.7), (5.75, 2.5))
    for g, x, y, turn in gas:
        pt.molecule(c, (x, y), g, r=0.2, turn=turn)
        if (x, y) != (3.3, 2.1):                  # there the drop hangs
            pt.molecule(c, (x + 6.75, y), g, r=0.2, turn=turn)
    for k, (x, y) in enumerate(water):
        pt.molecule(c, (x, y), "H2O", r=0.2, turn=47 * k)
    c.circle((9.95, 3.4), 0.98, color=WATER, width=1.0, fill=PALE)
    for k in range(5):
        a = math.radians(72 * k + 18)
        pt.molecule(c, (9.95 + 0.62 * math.cos(a), 3.4 + 0.62 * math.sin(a)), "H2O", r=0.2, turn=50 * k + 20)
    pt.molecule(c, (9.95, 3.42), "H2O", r=0.2, turn=0)
    pt.molecule(c, (11.5, 4.1), "H2O", r=0.2, turn=70)
    pt.molecule(c, (8.55, 4.2), "H2O", r=0.2, turn=200)
    arrow(c, [(10.95, 3.2), (12.0, 2.75)], "energy")
    arrow(c, [(9.7, 2.35), (9.45, 1.35)], "energy")
    words(c, 3.35, 0.95, "All the water is still a vapour.")
    words(c, 3.35, 0.5, "This end has the lower heating value.", colour=SMOKE)
    words(c, 10.1, 0.95, "Most of the water is a drop.")
    words(c, 10.1, 0.5, "All of it liquid: the higher value.", colour=ENERGY)
