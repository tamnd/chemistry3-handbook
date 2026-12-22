"""F2, Chapter 9, fig:tlc-lab-plate-lanes. Salicylic acid, aspirin and an old tablet on one plate, from measured values."""

from _f2_09 import page, ruler
from _f2_09_plate import plate

from chb.figlib import WIDE, figure

WAY = 55
SA, ASP = round(0.56 * WAY), round(0.80 * WAY)     # Pyka-Pajak 2018: 0.56 and 0.80 on silica, in one liquid
assert (SA, ASP) == (31, 44)
LANES = (("S", 7), ("B", 18), ("A", 29), ("T", 40))


@figure("f2-09-lab-plate-lanes", size=(WIDE, 2.85), kind="apparatus",
        alt="A plate under the lamp beside a ruler with its zero at the start line. The front is at 55 millimetres. Lane S has a spot at 31, lane A one at 44, lane B both. Lane T has a dark spot at 44 and a pale one at 31.")
def plate_lanes(c):
    page(c, WIDE, 2.85)
    k = 0.088
    spots = [(7, SA, 1.0), (18, SA, 1.0), (18, ASP, 1.0), (29, ASP, 1.0), (40, ASP, 0.95), (40, SA, 0.35)]
    p = plate(c, (0.9, 0.35), k, w=47, h=74, front=WAY, lanes=[x for _, x in LANES], names=[n for n, _ in LANES], spots=spots)
    ruler(c, p(47, 0)[0] + 0.04, p(0, 0)[1], k, 60)
    for i, words in enumerate(("S: salicylic acid", "B: both on one spot", "A: aspirin", "T: an old tablet")):
        c.text((6.45, 4.9 - 0.52 * i), r"\strut " + words, pos="right", gap=0, size="footnotesize")
    c.text((6.45, 2.1), "ruler in mm", pos="right", gap=0, size="footnotesize")
