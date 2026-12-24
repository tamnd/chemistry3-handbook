"""F6, Chapter 9, fig:crd-screw. The screw of 1862 with the weights of 1869: one turn is 16 units of weight. Left the cylinder, right its skin laid flat.

This is the still picture. The moving one is interactive/table-that-turns."""

import math

from _f6_09 import FULL, GREY, SOURCE, TODAY, M, dot, figure, page, say, tint

ON = ("H", "Li", "Be", "B", "C", "N", "O", "F", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "K", "Ca", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Cu", "Zn", "As", "Se", "Br", "Rb", "Sr")
SODA, SULFUR = ("Li", "Na", "K", "Mn"), ("O", "S", "Se", "Br")
CX, R, FLAT, TILT = 2.2, 1.55, 0.36, 7.0        # the cylinder, and the weight that stands in front
TOP, UNIT = 7.55, 0.072                         # centimetres for one unit of weight, from the top down
LEFT, STEP = 5.35, 0.485                        # the flat skin: centimetres for one unit of weight along a turn


def spot(w):
    """The place on the cylinder, and whether it is in front."""
    a = 2 * math.pi * (w - TILT) / 16
    return (CX + R * math.sin(a), TOP - 0.2 - UNIT * w - FLAT * math.cos(a)), math.cos(a) >= -1e-9


def colour(s):
    return SOURCE if s in SODA else TODAY if s in SULFUR else GREY


@figure("f6-09-table-that-turns", size=(FULL, 3.1), aspect="auto", kind="periodic-table",
        alt="Left, a cylinder with a line that winds down around it. Li 7, Na 23, K 39 and Mn 55 stand over each other in front. Right, the skin of the cylinder laid flat, with six turns of 16 "
            "units. In one upright line are Li, Na, K and Mn. At the edge are O, S, then Se and Br. Rubidium, 85.4, is far from potassium.")
def screw(c):
    page(c, FULL, 3.1)
    end = 92
    for y in (TOP, TOP - 0.4 - UNIT * end):
        c.path([(CX + R * math.sin(t), y - FLAT * math.cos(t)) for t in (2 * math.pi * k / 72 for k in range(73))], color="#B9C0CA", width=0.8)
    for s in (-1, 1):
        c.segment((CX + s * R, TOP), (CX + s * R, TOP - 0.4 - UNIT * end), color="#B9C0CA", width=0.8)
    points = [spot(w / 4) for w in range(0, 4 * end + 1)]
    for (p, a), (q, b) in zip(points, points[1:], strict=False):
        c.segment(p, q, color="#9A7B4F" if a and b else "#D9CDB8", width=1.4 if a and b else 0.8)
    for s in ON:
        p, front = spot(M[s])
        if front:
            dot(c, *p, "source", r=0.07) if s in SODA else c.circle(p, 0.06, color=GREY, fill="white", width=0.8)
            if s in SODA:
                say(c, p[0], p[1] - 0.27, f"{s} {M[s]:g}", color=SOURCE)
    at = lambda w: (LEFT + STEP * (w % 16), TOP - 0.55 - 1.13 * (w // 16) - 0.024 * (w % 16))
    for name, k in ((SODA, 7), (SULFUR, 0)):
        c.segment((LEFT + STEP * k, TOP + 0.05), (LEFT + STEP * k, 0.65), color=tint(colour(name[0]), 0.55), width=5)
    for turn in range(6):
        a, b = at(16 * turn), at(16 * turn + 15.999)
        c.segment(a, b if turn < 5 else at(end), color="#9A7B4F", width=1.2)
        say(c, LEFT + STEP * 16 + 0.1, b[1], str(16 * turn + 16) if turn < 5 else "", pos="right", color=GREY)
    for n, s in enumerate(ON):
        x, y = at(M[s])
        kind = colour(s)
        c.circle((x, y), 0.07, color=kind, fill=kind if kind != GREY else "white", width=0.9)
        near = [t for t in ON if t != s and M[t] // 16 == M[s] // 16 and abs(M[t] - M[s]) < 1.7]
        down = near and n % 2
        say(c, x, y + (-0.27 if down else 0.27), "Ni, Co" if s == "Co" else s, color=kind)
    say(c, LEFT + STEP * 8, 0.25, "one turn is 16 units of weight", color=GREY)
