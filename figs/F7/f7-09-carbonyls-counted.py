"""F7, Chapter 9, fig:see-carbonyls. Eight complexes with carbon monoxide: the bands of the stretch in both lights, counted from the rows."""

import math

from _f7 import group, page
from _f7_08 import CUBE, FIVE, ROWS, fall, formula, stay_on
from _f7_08 import spot3 as spot
from _f7_09 import INFRARED, RAMAN, lights

from chb.figlib import FULL, figure

AX = {"x": (1, 0, 0), "-x": (-1, 0, 0), "y": (0, 1, 0), "-y": (0, -1, 0), "z": (0, 0, 1), "-z": (0, 0, -1)}


def ring(z, start=0):
    r = math.sqrt(1 - z * z)
    return [(r * math.cos(math.radians(start + a)), r * math.sin(math.radians(start + a)), z) for a in (0, 120, 240)]


H = math.sqrt(0.5)
LOW, HIGH = [(0, H, -H), (0, -H, -H)], [(0, H, H), (0, -H, H)]
UP, DOWN = ring(math.sqrt(1 / 3)), ring(-math.sqrt(1 / 3), 60)
LIST = (("M(CO)6", "", "Oh", list(AX.values()), []), ("M(CO)5L", "", "C4v", [AX[k] for k in ("x", "-x", "y", "-y", "z")], [AX["-z"]]),
        ("M(CO)4L2", "trans", "D4h", [AX[k] for k in ("x", "-x", "y", "-y")], [AX["z"], AX["-z"]]), ("M(CO)4L2", "cis", "C2v", HIGH + [AX["x"], AX["-x"]], LOW),
        ("M(CO)3L3", "fac", "C3v", UP, DOWN), ("M(CO)3L3", "mer", "C2v", [AX[k] for k in ("z", "y", "-y")], [AX[k] for k in ("-z", "x", "-x")]),
        ("Fe(CO)5", "", "D3h", [tuple(v / math.hypot(*p) for v in p) for p in FIVE[1:]], []), ("Ni(CO)4", "", "Td", [tuple(v / math.sqrt(3) for v in p) for p in CUBE], []))
WANT = ((1, 2), (3, 4), (1, 2), (4, 4), (2, 2), (3, 3), (2, 3), (1, 2))


@figure("f7-09-carbonyls-counted", size=(FULL, 3.5), kind="drawing",
        alt="Eight complexes with the number of bands of the stretch of carbon monoxide, infrared first and Raman second. M(CO)6: 1 and 2. M(CO)5L: 3 and 4. Trans M(CO)4L2: 1 and 2. Cis M(CO)4L2: 4 and 4. Fac M(CO)3L3: 2 and 2. Mer M(CO)3L3: 3 and 3. Fe(CO)5: 2 and 3. Ni(CO)4: 1 and 2.")
def eight(c):
    page(c, FULL, 3.5)
    for x0 in (0, 6.73):
        c.text((x0 + 4.75, 8.55), "infrared", size="small", color=INFRARED)
        c.text((x0 + 6.05, 8.55), "Raman", size="small", color=RAMAN)
    for k, (name, form, g, ends, other) in enumerate(LIST):
        x0, y = 6.73 * (k // 4), 7.3 - 2.05 * (k % 4)
        parts = []
        v = (24, 16, 0.78, (x0 + 1.05, y))
        for p in ends:
            q, z = spot(p, v)
            parts.append((z, q, True))
        for p in other:
            q, z = spot(p, v)
            parts.append((z, q, False))
        for z, q, on in sorted(parts, key=lambda t: t[0]):
            if z <= 0:
                stick(c, v[3], q, on)
        c.circle(v[3], 0.15, color="ink", fill="#CBD5E1", width=1.0)
        for z, q, on in sorted(parts, key=lambda t: t[0]):
            if z > 0:
                stick(c, v[3], q, on)
        c.label((x0 + 3.05, y + 0.28), formula(name), pos="center", size="small")
        c.label((x0 + 3.05, y - 0.28), (r"\text{" + form + r"}\;\;" if form else "") + group(g), pos="center", size="small", color="mutedtext")
        n = fall(g, stay_on(g, ends))
        assert sum(m * round(ROWS[g][r][0]) for r, m in n.items()) == len(ends)
        counts = tuple(sum(m for r, m in n.items() if r in light) for light in lights(g))
        assert counts == WANT[k], (name, form, n, counts)
        for x, many, color in ((4.75, counts[0], INFRARED), (6.05, counts[1], RAMAN)):
            c.text((x0 + x, y), str(many), color=color)
    c.segment((6.73, 0.3), (6.73, 8.4), color="light", width=1.0)


def stick(c, a, b, on):
    c.segment(a, b, width=1.2)
    c.circle(b, 0.13 if on else 0.12, color="ink", fill="#111827" if on else "white", width=1.0)
