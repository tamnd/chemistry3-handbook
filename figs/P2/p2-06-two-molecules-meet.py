"""P2, Chapter 6, fig:fas-two-molecules-meet. Energy and angle: only the part along the line of centres counts.

The still picture of interactive/two-molecules-meet: four meetings, and their places on a map of energy and angle.
"""

import math

from _p2_06 import MARK

from chb.figlib import FULL, figure
from chb.figlib import MARK as MARKS
from chb.figlib import physics as pl

EA_50 = 50.0                                           # kJ/mol
CASES = ((80, 15), (80, 60), (40, 15), (40, 60))       # kJ/mol, degrees
A, B = "#C06A12", "#4C7391"


def along(e, angle):
    """The energy along the line of centres, for hard balls that meet with the energy e at this angle."""
    return e * math.cos(math.radians(angle)) ** 2


assert [along(*k) >= EA_50 for k in CASES] == [True, False, False, False] and round(along(80, 15)) == 75


@figure("p2-06-two-molecules-meet", size=(FULL, 2.9), kind="particles",
        alt="Left, four meetings of two balls. With 80 kJ/mol and nearly head-on they react. With 80 kJ/mol and a "
            "glancing hit, or with 40 kJ/mol, they bounce. Right, a map of energy against angle: the shaded part, "
            "where they react, starts at 50 kJ/mol for a head-on hit and bends up for glancing hits; one of four dots "
            "lies in it.")
def two_molecules_meet(c):
    r = 0.95
    for i, (e, angle) in enumerate(CASES):
        x, y = 1.8 + 6.4 * (i % 2), 7.4 - 5.6 * (i // 2)
        turn = math.radians(angle)                     # the line of centres is turned by the angle; A flies to the right
        n = (math.cos(turn), -math.sin(turn))
        c.circle((x, y), r, color=A, fill=A, width=0.6)
        c.circle((x + 2 * r * n[0], y + 2 * r * n[1]), r, color=B, fill=B, width=0.6)
        long = 2.6 * math.sqrt(e / 80)
        c.arrow((x, y), (x + long, y), width=1.4)
        c.path([(x - 0.9 * n[0], y - 0.9 * n[1]), (x + 2.9 * r * n[0], y + 2.9 * r * n[1])], width=0.7,
               dash="dashed", layer=MARKS)
        c.label((x - 1.3, y + 1.6), str(i + 1), pos="center")
        c.text((x - 0.8, y + 1.6), f"{e} kJ/mol, {angle}°", pos="right", gap=0)
        ok = along(e, angle) >= EA_50
        c.text((x + 0.8, y - 3.05), "they react" if ok else "they bounce", color=MARK if ok else "ink")
    f = pl.Frame(c, (0, 90), (0, 100), box=(14.8, 0, 22.6, 8.4))
    f.axes(r"\theta", "E", "°", "kJ/mol", xticks=(0, 30, 60, 90), yticks=(0, 50, 100), over=0.5)
    edge = [(a, EA_50 / math.cos(math.radians(a)) ** 2) for a in range(46)]
    c.region([f(*p) for p in [*edge, (0, 100)]], color=MARK, k=0.75)
    c.curve([f(*p) for p in edge], color=MARK, width=1.4)
    c.text(f(17, 90), "react", color=MARK, pos="center")
    c.text(f(66, 22), "bounce", pos="center")
    for i, (e, angle) in enumerate(CASES):
        c.point(f(angle, e), r=2.4, color=MARK if i == 0 else "ink")
        c.label(f(angle, e), str(i + 1), pos="right", gap=3)
