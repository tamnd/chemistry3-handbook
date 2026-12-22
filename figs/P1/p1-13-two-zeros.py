"""P1, Chapter 13, fig:gas-two-zeros. The scale of a tyre gauge starts at 100 kPa of whole pressure, and what this does to a pump."""

from _p1_13 import AIR, MERCURY, PUSH, tint

from chb.figlib import FULL, figure

ROOM, GAUGE, TAKEN = 100, 400, 100                      # kPa, kPa, mL, from the example of the pump
OPEN, WRONG = TAKEN * ROOM / (ROOM + GAUGE), TAKEN * ROOM / GAUGE
assert (OPEN, WRONG) == (20, 25)


@figure("p1-13-two-zeros", size=(FULL, 2.5), kind="drawing",
        alt="Above, one bar with two scales. The scale of the whole pressure runs from 0 to 500 kPa. The scale of the gauge has "
            "its zero at 100 kPa of whole pressure and shows 400 at the end. Below, a pump with a scale of its volume: the piston goes "
            "from 100 mL to 20 mL before the valve opens.")
def two_zeros(c):
    k, x0, y = 0.044, 6.0, 8.6
    at = lambda p: x0 + k * p  # noqa: E731
    c.polygon([(at(0), y), (at(100), y), (at(100), y + 1.5), (at(0), y + 1.5)], fill=tint(MERCURY, 0.65), color="ink", width=0.7)
    c.polygon([(at(100), y), (at(500), y), (at(500), y + 1.5), (at(100), y + 1.5)], fill=tint(AIR, 0.75), color="ink", width=0.7)
    c.text((at(50), y + 0.75), "flat tyre")
    c.text((at(300), y + 0.75), "what the pump has added")
    for p in range(0, 501, 100):
        c.segment((at(p), y + 1.5), (at(p), y + 1.85), width=0.8)
        c.text((at(p), y + 2.5), str(p))
        if p >= 100:
            c.segment((at(p), y), (at(p), y - 0.35), width=0.8)
            c.text((at(p), y - 1.0), str(p - 100), color=PUSH)
    c.text((x0 - 0.6, y + 2.5), "whole pressure", pos="left")
    c.text((x0 - 0.6, y - 1.0), "on the gauge", pos="left", color=PUSH)
    c.text((at(500) + 0.7, y + 2.5), "kPa", pos="right")
    c.text((at(500) + 0.7, y - 1.0), "kPa", pos="right", color=PUSH)
    # the pump: its valve is on the left, and 1 mL is 0.22 wide
    m, low, high = 0.22, 2.0, 4.6
    pos = lambda v: x0 + m * v  # noqa: E731
    c.polygon([(x0, low), (pos(OPEN), low), (pos(OPEN), high), (x0, high)], fill=tint(AIR, 0.45), color="none", width=0)
    c.path([(pos(100) + 0.6, high), (x0, high), (x0, low), (pos(100) + 0.6, low)], width=1.0)
    for v, colour, dash in ((TAKEN, "muted", "dashed"), (OPEN, "ink", None)):
        c.polygon([(pos(v), low), (pos(v) + 0.5, low), (pos(v) + 0.5, high), (pos(v), high)], color=colour, width=0.8,
                  **({"dash": dash} if dash else {"fill": tint("ink", 0.6)}))
    c.arrow((pos(TAKEN) - 0.4, (low + high) / 2), (pos(OPEN) + 0.9, (low + high) / 2), color=PUSH, width=1.8)
    c.text((pos(62), high + 0.7), "until here no air goes into the tyre", color=PUSH)
    for v in range(0, 101, 20):
        c.segment((pos(v), low), (pos(v), low - 0.35), width=0.8)
        c.text((pos(v), low - 1.0), str(v))
    c.text((x0 - 0.6, (low + high) / 2), "the pump", pos="left")
    c.text((pos(100) + 0.7, low - 1.0), "mL", pos="right")
