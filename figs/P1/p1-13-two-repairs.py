"""P1, Chapter 13, fig:gas-two-repairs. The parts of the equation of van der Waals for carbon dioxide at 300 K and 40 bar."""

from _p1_13 import AIR, MERCURY, PUSH, tint
from _p1_13_real import VOLUME, A, B, R, T, waals

from chb.figlib import WIDE, figure

V = VOLUME["CO2"][40]
SIMPLE, LESS_ROOM, PULL = R * T / V, R * T / (V - B), A / V ** 2
assert [round(p, 1) for p in (SIMPLE, LESS_ROOM, PULL, waals(V, A, B))] == [52.1, 57.2, 16.0, 41.3]
ROWS = (("the simple law", 0, SIMPLE, MERCURY, f"{SIMPLE:.1f}"), ("less free room", SIMPLE, LESS_ROOM, PUSH, "+ 5.1"),
        ("the pull", LESS_ROOM, LESS_ROOM - PULL, AIR, "− 16.0"), ("both repairs", 0, LESS_ROOM - PULL, MERCURY, "41.3"),
        ("measured", 0, 40, "ink", "40"))
assert round(LESS_ROOM - SIMPLE, 1) == 5.1


@figure("p1-13-two-repairs", size=(WIDE, 2.1), kind="graph",
        alt="Five bars on a scale of pressure in bar. The simple law gives 52.1. The size of the molecules adds 5.1. The pull takes "
            "16.0 away. What is left is 41.3, close to the measured 40.")
def two_repairs(c):
    c.aspect = "auto"
    c.view(-19, 70, -1.0, 5.1)
    for k, (name, a, b, colour, value) in enumerate(ROWS):
        y = 4.2 - k
        c.polygon([(a, y), (b, y), (b, y + 0.62), (a, y + 0.62)], fill=tint(colour, 0.55), color="ink", width=0.7)
        c.text((-1, y + 0.31), name, pos="left", gap=1)
        c.text((max(a, b) + 1, y + 0.31), value, pos="right", gap=1)
        if k < 3:                                       # the end of this bar is the start of the next one
            c.segment((b, y), (b, y - 0.38), color="muted", width=0.7, dash="dashed")
    c.segment((0, 0), (62, 0), width=0.8)
    for p in range(0, 61, 10):
        c.segment((p, 0), (p, -0.12), width=0.8)
        c.text((p, -0.12), f"{p} bar" if p == 60 else str(p), pos="below", gap=2)
