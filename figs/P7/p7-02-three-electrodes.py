"""P7, Chapter 2, fig:sit-three-electrodes. One loop works, the other one asks."""

from _p7 import COPPER, ELECTRON, METAL, STRUT, liquid, page, plate, vessel
from _p7_02 import dial

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-02-three-electrodes", size=(FULL, 2.9), kind="apparatus",
        alt="Three electrodes in one glass. At the left the counter electrode, in the middle the electrode under study, at the right the "
            "reference in its tube. A source and a meter for amperes are in the loop between counter electrode and the one under "
            "study, with an arrow for the electrons. A meter for volts is between the one under study and the reference.")
def three(c):
    page(c, FULL, 2.9)
    x0, x1 = 3.4, 10.2
    liquid(c, x0, 0.4, x1, 3.0)
    vessel(c, x0, 0.4, x1, 3.6)
    a, b, r = 4.3, 7.0, 8.1
    plate(c, a - 0.2, 0.8, a + 0.2, 4.3, METAL)
    plate(c, b - 0.2, 0.8, b + 0.2, 4.3, COPPER)
    c.path([(r - 0.2, 4.3), (r - 0.2, 1.3), (r, 0.95), (r + 0.2, 1.3), (r + 0.2, 4.3)], width=1.0, fill="white")
    c.segment((r, 1.5), (r, 4.5), color=METAL, width=2.0)
    top = 6.2
    ph.wire(c, [(a, 4.3), (a, top), (4.75, top)])
    ph.wire(c, [(b, 4.3), (b, top), (6.75, top)])
    c.path([(4.75, top - 0.35), (6.0, top - 0.35), (6.0, top + 0.35), (4.75, top + 0.35)], closed=True, width=0.9, fill="white")
    c.text((5.375, top), STRUT + "source")
    c.segment((6.0, top), (6.75, top))
    c.arrow((a - 0.28, 4.7), (a - 0.28, 5.7), color=ELECTRON, width=1.2)
    c.arrow((b - 0.28, 5.7), (b - 0.28, 4.7), color=ELECTRON, width=1.2)
    c.label((5.65, 5.2), r"\mathrm{e^-}", pos="center", color=ELECTRON)
    ph.wire(c, [(b, 5.2), (b + 0.6, 5.2), (b + 0.6, 6.2), (8.7, 6.2)])
    ph.wire(c, [(r, 4.5), (r, 5.0), (10.6, 5.0), (10.6, 6.2), (9.6, 6.2)])
    dial(c, 9.15, 6.2, "", 0.45)
    c.circle((b, 5.2), 0.06, width=0.5, fill="ink")
    c.text((3.2, 2.35), STRUT + "counter", pos="left", gap=0)
    c.text((3.2, 1.9), STRUT + "electrode", pos="left", gap=0)
    c.arrow((3.25, 2.1), (a - 0.28, 2.1), width=0.6)
    c.text((10.4, 2.35), STRUT + "reference", pos="right", gap=0)
    c.arrow((10.35, 2.3), (r + 0.28, 2.3), width=0.6)
    c.text((b - 0.35, 2.1), STRUT + "under", pos="left", gap=0)
    c.text((b - 0.35, 1.65), STRUT + "study", pos="left", gap=0)
    c.text((3.9, 5.2), STRUT + "this loop works", pos="left", gap=0)
    c.text((10.8, 5.6), STRUT + "this loop", pos="right", gap=0)
    c.text((10.8, 5.15), STRUT + "asks", pos="right", gap=0)
