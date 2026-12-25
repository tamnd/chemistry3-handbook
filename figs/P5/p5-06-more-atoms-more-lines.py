"""P5, Chapter 6, fig:nmd-more-lines. The places of all dances of four gases (nistvibtables2026)."""

from _p5 import page, says
from _p5_06 import Axis

from chb.figlib import figure

GASES = [("methane, CH$_4$", 9, (2917, 1534, 3019, 1306)),
         ("ethene, C$_2$H$_4$", 12, (3026, 1623, 1342, 1023, 3103, 1236, 949, 943, 3106, 826, 2989, 1444)),
         ("ethane, C$_2$H$_6$", 18, (2954, 1388, 995, 289, 2896, 1379, 2969, 1468, 1190, 2985, 1469, 822)),
         ("propane, C$_3$H$_8$", 27, (2977, 2962, 2887, 1476, 1462, 1392, 1158, 869, 369, 2967, 1451, 1278, 940, 216, 2968, 2887, 1464, 1378,
                                     1338, 1054, 922, 2973, 2968, 1472, 1192, 748, 268))]
ATOMS = (5, 6, 8, 11)
assert [3 * n - 6 for n in ATOMS] == [g[1] for g in GASES] and [len(g[2]) for g in GASES] == [4, 12, 12, 27]
assert not [p for g in GASES for p in g[2] if 1650 < p < 2850]


@figure("p5-06-more-atoms-more-lines", size=(5.3, 2.4), kind="graph",
        alt="Four rows of short lines on a scale from 3300 on the left to 100 on the right. Methane has four places, ethene twelve, ethane twelve and propane twenty-seven. Each gas has a group near 3000, nothing between 2850 and 1650, and the other lines from 1650 downward.")
def more(c):
    page(c, 5.3, 2.4)
    a = Axis(c, 4.6, 13.0, 3300, 100, 1.25)
    a.draw((3000, 2000, 1000), at=11.4)
    for k, (name, dances, places) in enumerate(GASES):
        y = 4.75 - 1.05 * k
        c.segment((4.6, y), (13.0, y), color="light", width=0.7)
        c.text((0.4, y + 0.42), r"\strut " + name, pos="right", size="small", gap=0)
        c.text((0.4, y + 0.02), rf"\strut {dances} dances", pos="right", size="small", color="mutedtext", gap=0)
        for p in places:
            c.segment((a(p), y), (a(p), y + 0.65), width=0.9)
    says(c, 7.6, 0.5, "measured places, all lines equally tall")
