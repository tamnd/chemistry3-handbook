"""F7, Chapter 9, fig:see-ethene. The measured places of ethene, and the molecule seen from two sides."""

from _f7 import page
from _f7_08 import ETHENE, ball_and_stick, ruler
from _f7_09 import seen, two_lights

from chb.figlib import FULL, figure


@figure("f7-09-problem-ethene-two-lights", size=(FULL, 3.2), kind="graph",
        alt="Above: a molecule of ethene seen from above, with two carbon atoms in the middle and two hydrogen atoms at each end, and seen along the line of the two carbon atoms, with one carbon atom and two hydrogen atoms in one line. Below: a ruler from 500 to 3500 per centimetre. In the infrared there are places at 826, 949, 1444, 2989 and 3106. In Raman light there are places at 943, 1236, 1342, 1623, 3026 and 3103.")
def ethene(c):
    page(c, FULL, 3.2)
    symbols, sticks = "CCHHHH", [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)]
    lying = [(p[0], p[2], p[1]) for p in ETHENE]                                          # the line C-C to the right
    end = [(0.01 * p[2], p[1], p[0]) for p in ETHENE]                                            # the line C-C toward the reader
    ball_and_stick(c, (0, 0, 0.85, (3.9, 6.45)), symbols, lying, sticks, size=1.1)
    ball_and_stick(c, (0, 0, 0.85, (9.9, 6.45)), symbols, end, sticks, size=1.1)
    c.text((3.9, 5.0), "from above", size="small", color="mutedtext")
    c.text((9.9, 5.0), "along the line C-C", size="small", color="mutedtext")
    infrared, raman = seen("C2H4")
    assert sum(abs(a - b) < 10 for a in infrared for b in raman) == 2
    x = ruler(c, 500, 3500, 1.7, 12.9, 0.9, 500)
    c.label((7.3, 0.2), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
    two_lights(c, x, 3.0, infrared, raman, ends=(1.7, 12.9), height=0.65)
