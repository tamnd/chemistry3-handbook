"""P7, Chapter 13, fig:pwr-lithium-between-sheets. LiC6 from the side and from above. The rings have the size of graphite, 142 pm from atom to atom; the distance of the
sheets is drawn wider than the 335 pm of empty graphite. The twin to turn is interactive/lithium-between-sheets."""

import math

from _p7_13 import CARBON, LITHIUM, MARK, STRUT, page, tint

from chb.figlib import FULL, figure

CC, GAP = 1.42, 3.7                                    # angstrom
A = CC * math.sqrt(3)


def centres(n):
    """The middles of the rings near the origin, with a mark for each third one."""
    out = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            if abs(i + j) <= n:
                out.append((A * (i + j / 2), A * j * math.sqrt(3) / 2, (i - j) % 3 == 0))
    return out


def sheet(n):
    """The bonds of a sheet as pairs of places."""
    seen = {}
    for x, y, _ in centres(n):
        ring = [(x + CC * math.cos(math.radians(30 + 60 * k)), y + CC * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
        for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
            seen[tuple(sorted(((round(p[0], 2), round(p[1], 2)), (round(q[0], 2), round(q[1], 2)))))] = (p, q)
    return list(seen.values())


GUESTS = [(x, y) for x, y, taken in centres(2) if taken]
assert len(GUESTS) == 7 and abs(min(math.hypot(*p) for p in GUESTS if p != (0, 0) and math.hypot(*p) > 0.1) - A * math.sqrt(3)) < 1e-9


@figure("p7-13-lithium-between-sheets", size=(FULL, 2.7), kind="molecule-3d",
        alt="Left, seen from the side: two flat sheets of carbon rings, one above the other, with seven balls of lithium in one layer between them. Right, seen from above: a net of six-sided rings. A ball lies over the middle of one ring, and six more lie "
            "around it, each over a ring that is not its neighbour.")
def sheets(c):
    page(c, FULL, 2.7)
    # from the side
    s, tilt, turn = 0.45, math.radians(14), math.radians(12)

    def at(x, y, z):
        u, v = x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn)
        f = 1 - 0.022 * v
        return 3.2 + s * u * f, 3.2 + s * f * (z * math.cos(tilt) + v * math.sin(tilt))
    net = sheet(2)
    for z in (-GAP / 2, GAP / 2):
        if z > 0:
            for x, y in sorted(GUESTS, key=lambda p: -(p[0] * math.sin(turn) + p[1] * math.cos(turn))):
                c.circle(at(x, y, 0), 0.24, color=LITHIUM, width=0.7, fill=tint(LITHIUM, 0.35), layer=MARK)
        for p, q in net:
            c.segment(at(*p, z), at(*q, z), color=CARBON, width=1.5, layer=MARK)
    c.text((3.2, 6.25), STRUT + "from the side")
    c.text((3.2, 0.6), STRUT + "two sheets of carbon, lithium between")
    # from above
    for p, q in net:
        c.segment((9.9 + s * p[0], 3.4 + s * p[1]), (9.9 + s * q[0], 3.4 + s * q[1]), color=CARBON, width=1.5)
    for x, y in GUESTS:
        c.circle((9.9 + s * x, 3.4 + s * y), 0.3, color=LITHIUM, width=0.7, fill=tint(LITHIUM, 0.35), layer=MARK)
    c.text((9.9, 6.25), STRUT + "from above")
