"""I2, Chapter 2, fig:lig-chain. A piece of the chain in CoCl2.2H2O, from the record 9009874. The chain runs from left to right."""

import math

from _i2_02 import HUE, page, places, space

from chb.figlib import FULL, figure

METAL_HUE = "#475569"
TURN, TILT, SCALE = 0, 27, 0.0096


def parts():
    """Three cobalt ions with all their neighbours. Every place is found from the seven atoms of the record by one step of the chain."""
    rows = [(e, p) for e, _, _, p in places(9009874)]
    cl = [p for e, p in rows if e == "Cl"]
    near, far = sorted((p for p in cl if p[2] > 0), key=lambda p: math.hypot(*p))
    step = (near[0] + far[0], 0.0, near[2] + far[2])
    assert (round(math.hypot(*near), 1), round(math.hypot(*far), 1), round(math.hypot(*step), 1)) == (245.9, 248.7, 356.9) or \
        abs(math.hypot(*step) - 356.9) < 0.15, (near, far, step)
    u = tuple(x / math.hypot(*step) for x in step)
    found = {}
    for k in (-1, 0, 1):
        for e, p in rows:
            q = [a + k * b for a, b in zip(p, step, strict=True)]
            along = sum(a * b for a, b in zip(q, u, strict=True))
            across = q[0] * u[2] - q[2] * u[0]
            found[tuple(round(v) for v in (along, q[1], across))] = (e, (along, q[1], across))
    atoms = [(p, {"O": "H2O"}.get(e, e), {"Co": METAL_HUE}.get(e) or HUE[e], {"Co": 0.36, "Cl": 0.36, "O": 0.33}[e]) for e, p in found.values()]
    kinds = [e for e, _ in found.values()]
    sticks = [(i, j, "ink") for i, a in enumerate(kinds) for j, b in enumerate(kinds)
              if a == "Co" and b != "Co" and math.dist(atoms[i][0], atoms[j][0]) < 260]
    return atoms, sticks, kinds


@figure("i2-02-chloride-in-a-chain", size=(FULL, 2.55), aspect="auto", kind="crystal",
        alt="Three cobalt ions in a row. Between two neighbours stand two chloride ions, one in front and one behind, and each cobalt has one water "
            "molecule above and one below. So each cobalt has four chloride and two water, and each chloride has two cobalt. Dots at both ends show that "
            "the chain goes on.")
def chloride_in_a_chain(c):
    page(c, FULL, 2.55)
    atoms, sticks, kinds = parts()
    assert [kinds.count(k) for k in ("Co", "Cl", "H2O", "O")] == [3, 8, 0, 6] and len(sticks) == 18
    space(c, (6.73, 3.2), atoms, sticks, TURN, TILT, SCALE)
    for s in (-1, 1):
        for k in range(3):
            c.point((6.73 + s * (6.0 + 0.25 * k), 3.2), color="muted", r=1.6)
