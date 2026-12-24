"""F7, Chapter 4, fig:mtb-mattress-walk. One move of a mattress repeated, and two moves in turn."""

from _f7 import TURN, page
from _f7_04 import BED, ROLL, mattress, roll

from chb.figlib import FULL, figure


@figure("f7-04-mattress-walk", size=(FULL, 2.75), kind="drawing",
        alt="Four rows with five positions of a mattress each. In the first three rows one half turn is repeated, about x, about y and about z, and only two positions come in turn. In the last row half turns about x and about y take turns, and four different positions come before the first one comes back.")
def walk(c):
    page(c, FULL, 2.75)
    for i, moves in enumerate(("XXXX", "YYYY", "ZZZZ", "XYXY")):
        y, at, seen = 6.25 - 1.75 * i, "E", ["E"]
        for name in moves:
            at = roll(name, at)
            seen.append(at)
        assert len(set(seen)) == (4 if i == 3 else 2) and seen[-1] == "E"
        for k, name in enumerate(seen):
            x = 1.05 + 2.83 * k
            mattress(c, (x, y), *ROLL[name], w=1.55, h=0.85, r=0.08)
            if k < 4:
                c.arrow((x + 0.92, y - 0.05), (x + 1.92, y - 0.05), color=TURN, width=1.1)
                c.label((x + 1.42, y + 0.28), BED[moves[k]], pos="center", color=TURN, size="footnotesize")
        if i < 3:
            c.segment((0.2, y - 0.86), (13.2, y - 0.86), color="light", width=0.7)
