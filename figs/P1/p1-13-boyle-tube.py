"""P1, Chapter 13, fig:gas-boyle-tube. The bent tube of 1662 at three moments, with true heights."""

from _p1_13 import AIR, MARK, MERCURY, mixed, number, printed, tint

from chb.figlib import BACK, FULL, figure

ROWS = printed()
U = 0.1                                                 # units of the drawing for one inch
W, GAP, TOP = 0.42, 1.3, 104                            # the width of a leg, their distance, the top of the long leg


def tube(c, x, spaces):
    rise = number(ROWS[spaces][1])                      # inches of mercury between the two levels
    low = (48 - spaces) / 4                             # inches, the level in the short leg
    high = low + rise
    assert high < TOP
    x2 = x + GAP

    def bend(a, b, level_a, level_b, n=24):
        """The outline of the filled part between the walls: down the left leg, round, and up the right leg."""
        import math
        mid = (x + x2 + W) / 2
        out = [(x, level_a * U)]
        out += [(mid - a * math.cos(math.pi * k / n), -a * math.sin(math.pi * k / n)) for k in range(n + 1)]
        out += [(x2 + W, level_b * U), (x2, level_b * U)]
        out += [(mid + b * math.cos(math.pi * k / n), -b * math.sin(math.pi * k / n)) for k in range(n + 1)]
        return [*out, (x + W, level_a * U)]
    outer, inner = (GAP + W) / 2, (GAP - W) / 2
    c.path(bend(outer, inner, high, low), closed=True, color=None, fill=tint(MERCURY, 0.35), layer=BACK)
    c.path([(x2, low * U), (x2 + W, low * U), (x2 + W, 12 * U), (x2, 12 * U)], closed=True, color=None,
           fill=tint(AIR, 0.55), layer=BACK)
    walls = bend(outer, inner, TOP, 12)
    c.path(walls, width=0.9)
    for q in range(0, 13):
        c.segment((x2 + W, q * U), (x2 + W + (0.2 if q % 6 == 0 else 0.11), q * U), width=0.4)
    for level, a in ((low, x2 + W + 0.3), (high, x - 0.25)):
        c.segment((x - 0.9, level * U), (a, level * U), color="muted", width=0.4, dash="dashed", layer=BACK)
    if rise:
        c.arrow((x - 0.65, low * U), (x - 0.65, high * U), color=MARK, width=0.9)
        c.arrow((x - 0.65, high * U), (x - 0.65, low * U), color=MARK, width=0.9)
        c.label((x - 0.75, (low + high) / 2 * U), mixed(ROWS[spaces][1]) + r"\ \mathrm{in}", pos="left", color=MARK)
    c.text((x + GAP / 2 + W / 2, -1.75), f"air: {spaces} spaces", color=AIR)


@figure("p1-13-boyle-tube", size=(FULL, 3.6), kind="apparatus",
        alt="Three bent glass tubes with a long open leg and a short closed leg. In the first the mercury is level and the "
            "air fills 48 spaces. In the second the air has 24 spaces and the mercury in the long leg stands 29 and "
            "11 sixteenths inches higher. In the third the air has 12 spaces and the mercury stands 88 and 7 sixteenths "
            "inches higher. A ruler beside them shows two metres.")
def boyle_tube(c):
    m = 39.37 * U
    c.segment((-2.6, 0), (-2.6, 2 * m), width=0.9)
    for k in range(5):
        c.segment((-2.6, k * m / 2), (-2.35 if k % 2 == 0 else -2.47, k * m / 2), width=0.8)
    for k in (0, 1, 2):
        c.text((-2.7, k * m), f"{k} m" if k else "0", pos="left")
    for x, spaces in ((0, 48), (5.6, 24), (11.2, 12)):
        tube(c, x, spaces)
    c.text((2.0, 9.4), "open", pos="right")
    c.arrow((1.95, 9.55), (0.5, 10.3), width=0.6, color="muted")
    c.text((1.5, 3.2), "closed", pos="right")
    c.arrow((2.0, 2.85), (1.55, 1.3), width=0.6, color="muted")
