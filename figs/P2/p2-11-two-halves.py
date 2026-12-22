"""P2, Chapter 11, fig:ele-two-halves. Electrons as pins of puzzle pieces: one copper atom needs two silver ions."""

from _p2_11 import ELECTRON, electron

from chb.figlib import BACK, FULL, MARK, figure, tint
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"         # metals, solutions and an indicator: no other colours in dark mode

W, H, PIN = 4.1, 0.95, 0.62


def giver(c, x, y, h, pins):
    """The piece of the metal that gives: a pin for each electron on its right side."""
    c.path([(x, y), (x + W, y), (x + W, y + h), (x, y + h)], closed=True, width=0.8, fill=tint("muted", 0.86), layer=BACK)
    for p in pins:
        c.path([(x + W, p - 0.1), (x + W + PIN, p - 0.1), (x + W + PIN, p + 0.1), (x + W, p + 0.1)], closed=True, width=0.5,
               fill=tint(ELECTRON, 0.7), layer=BACK)
        electron(c, (x + W + PIN, p), 0.2)


def taker(c, x, y):
    """The piece of the ion that takes: a hole in its left side, as deep as a pin is long."""
    m, d, r = y + H / 2, PIN + 0.02, 0.23
    c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H), (x, m + 0.12), (x + d - 0.2, m + 0.12), (x + d - 0.14, m + r),
            (x + d + 0.14, m + r), (x + d + 0.24, m), (x + d + 0.14, m - r), (x + d - 0.14, m - r), (x + d - 0.2, m - 0.12),
            (x, m - 0.12)], closed=True, width=0.8, fill=tint("muted", 0.93), layer=BACK)


@figure("p2-11-two-halves", size=(FULL, 3.2), kind="drawing",
        alt="Above, a piece with a copper atom that becomes a copper ion has two pins, each with an electron, and one "
            "piece with a silver ion has one hole: one pin stays free, and they do not fit. Below, the copper piece is "
            "joined to two silver pieces, and both pins sit in a hole.")
def halves(c):
    ch.conserved({"Cu": 1, "Ag+": 2}, {"Cu^2+": 1, "Ag": 2})
    for y, n, gap in ((3.05, 1, 1.5), (0, 2, 0.0)):
        pins = (y + H / 2, y + H / 2 + H)
        giver(c, 0, y, 2 * H, pins)
        el.atom(c, (0.75, y + H), "Cu", r=0.42)
        c.arrow((1.4, y + H), (2.2, y + H))
        el.atom(c, (2.85, y + H), "Cu", r=0.42, charge=2)
        for k in range(n):
            yy = y + H * (1 - k)
            x = W + gap
            taker(c, x, yy)
            el.atom(c, (x + 1.55, yy + H / 2), "Ag", r=0.36, charge=1)
            c.arrow((x + 2.25, yy + H / 2), (x + 2.8, yy + H / 2))
            el.atom(c, (x + 3.35, yy + H / 2), "Ag", r=0.36)
    c.text((9.95, 3.05 + 1.5 * H), "one pin", pos="right", gap=0)
    c.text((9.95, 3.05 + 1.5 * H - 0.45), "stays free", pos="right", gap=0)
    c.text((8.6, 1.5 * H), "both pins sit", pos="right", gap=0)
    c.text((8.6, 1.5 * H - 0.45), "in a hole", pos="right", gap=0)
    c.text((2.05, -0.4), "copper gives two electrons", color="muted")
    c.text((W + 2.05, -0.4), "each silver ion takes one", color="muted")
    c.point((0, 5.1), r=0.01)
    assert MARK
