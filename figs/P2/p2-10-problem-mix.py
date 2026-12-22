"""P2, Chapter 10, fig:sto-exr-mix. For a problem: four pairs of clear solutions that are poured together."""

from _p2_02 import CLEAR, glass
from _p2_10 import LOGK

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOTH = ("0.0020", "0.010", "0.020", "0.050")
RATIO = [(float(x) / 2) ** 2 / 10 ** LOGK["CaSO4"] for x in BOTH]
assert [round(r, 2) for r in RATIO] == [0.04, 0.95, 3.8, 23.76]


@figure("p2-10-problem-mix", size=(FULL, 2.2), kind="drawing",
        alt="Four large glasses, numbered 1 to 4. Over each stand two small glasses with 50 mL, one of calcium chloride and one of "
            "sodium sulfate. Both have the same concentration: 0.0020 for glass 1, 0.010 for 2, 0.020 for 3, and 0.050 for 4.")
def mix(c):
    for k, x in enumerate(BOTH):
        x0 = 6.7 * k
        for dx, name in ((0.3, "CaCl2"), (3.3, "Na2SO4")):
            glass(c, x0 + dx, 4.3, 2.0, 2.2, 0.7, fill=CLEAR)
            c.label((x0 + dx + 1.0, 7.2), ch.tex(name), pos="center")
        c.arrow((x0 + 1.5, 4.0), (x0 + 2.2, 3.2), width=1.0)
        c.arrow((x0 + 4.1, 4.0), (x0 + 3.4, 3.2), width=1.0)
        glass(c, x0 + 1.3, 0, 3.0, 2.9, 0.75, fill=CLEAR)
        c.text((x0 + 2.8, 8.25), f"{x} mol/L")
        c.text((x0 + 2.8, -0.7), str(k + 1))
