"""F2, Chapter 8, fig:dis-still-in-pieces. The still goes up from below in six steps."""

from _f2_08 import BOTTOM, DYE, PUSH, Paper, bath, block, falling, grip, jack, rod, still, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
STEPS = ("flask and first clamp", "bath from below", "head and thermometer", "condenser, second clamp", "receiver, end open", "water on, then heat")
FULL_STILL = still(Paper(), stands=False)


def head_only(c, joint):
    """The still head without a condenser."""
    x, y = joint
    c.path([(x - 0.75, y - 0.9), (x + 0.75, y - 0.9), (x + 0.75, y + 2.6), (x + 4.4, y + 1.45), (x + 4.7, y + 2.4), (x + 0.75, y + 3.7), (x + 0.75, y + 5.2), (x - 0.75, y + 5.2)], closed=True,
           fill="white", width=1.0)
    ch.glass.thermometer(c, (x, y + 3.2), length=8.0, reading=0.12)
    c.path([(x - 0.75, y + 5.0), (x + 0.75, y + 5.0), (x + 0.95, y + 6.2), (x - 0.95, y + 6.2)], closed=True, fill="muted", width=0.6)


@figure("f2-08-still-in-pieces", size=(FULL, 3.6), panels=6, cols=3, kind="story",
        alt="Six pictures. First a flask with a blue liquid hangs in a clamp above an empty table. Then a table lifts a bath from below up to the flask. Then the still head with the thermometer sits "
            "on the flask. Then the condenser joins it, with a second clamp. Then the receiver stands under the open end. At last water runs through the condenser and the heat is on.")
def pieces(*cs):
    for k, (c, words) in enumerate(zip(cs, STEPS, strict=True), start=1):
        c.view(-12.0, 25.5, BOTTOM - 0.4, 23.0)
        c.caption = words
        if k >= 2:
            jack(c, 0, -2.8, BOTTOM)
            bath(c)
        if k == 1:
            jack(c, 0, -5.6, BOTTOM)
        s = still(c, heat=False, condenser=k >= 4, receiver=k >= 5, drop=k == 6, collected=3 if k == 6 else 0)
        if k == 3:
            head_only(c, s.joint)
            grip(c, s.first, w=2.7)
        if k == 2:
            c.arrow((8.0, -6.0), (8.0, -1.0), color=PUSH, width=1.2)
        if k == 6:
            for p, up in ((s.water_in, 1), (s.water_out, 1)):
                c.arrow((p[0], p[1] - 3.0 * (p is s.water_in)), (p[0], p[1] + 3.0 * (p is s.water_out)), color="#3B78A8", width=1.2)
            for x in (-3.0, 0.0, 3.0):
                c.arrow((x, -0.5), (x, 1.0 if x else -0.1), color=PUSH, width=1.0)
