"""P3, Chapter 8, fig:fug-surface. Pressure over volume and temperature for carbon dioxide, from the measured lines. The moving figure
interactive/pvt-surface-3d has the same net of points."""

import math

from _p3_08 import CRITICAL, HEAT, WORK, boil, co2, page, room, words

from chb.figlib import FULL, figure

V0, V1, T0, T1, P0, P1 = 0.046, 0.42, 286.25, 321.25, 35, 110
TEMPS = (286.25, 290.0, 294.65, 299.0, 302.4, 303.8, 304.1282, 308.65, 314.0, 321.25)
NL, NF, NG = 8, 8, 14                       # points on the liquid side, on the flat piece and on the side of the gas


def track(T):
    """The line of one temperature as points (V, p): the liquid from P1 down, the flat piece, the gas."""
    tc, pc, vc, _ = CRITICAL["CO2"]
    p, vl, vg = (pc, vc, vc) if abs(T - tc) < 1e-3 else boil(T) if T < tc else (None, vc, vc)
    top = room(P1, T, T < tc)
    def mid(a, b, n):
        return [a * (b / a) ** (k / n) for k in range(n + 1)]
    def one(V):
        return p if p and (abs(V - vl) < 1e-9 or abs(V - vg) < 1e-9) else co2(V, T)
    left, flat, right = mid(top, vl, NL), mid(vl, vg, NF), mid(vg, V1, NG)
    return [(V, one(V)) for V in left] + [(V, p or co2(vc, T)) for V in flat[1:]] + [(V, one(V)) for V in right[1:]]


def net():
    return [(T, track(T)) for T in TEMPS]


def place(V, T, p):
    """Volume (a scale of powers) to the right, temperature to the back, pressure up; in centimetres."""
    x, y, z = math.log(V / V0) / math.log(V1 / V0), (T - T0) / (T1 - T0), (p - P0) / (P1 - P0)
    return 1.5 + 7.6 * x + 2.9 * y, 1.35 + 1.75 * y + 5.0 * z


@figure("p3-08-pvt-surface-3d", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A surface in space over volume to the right and temperature to the back, with the pressure as its height. It falls from a steep wall at small volume to the "
            "right. In front a shaded piece is flat along each line of one temperature. It gets narrower to the back and ends at the critical point.")
def surface(c):
    page(c, FULL, 3.6)
    rows = net()
    # the floor and the axes
    floor = [place(V0, T0, P0), place(V1, T0, P0), place(V1, T1, P0), place(V0, T1, P0)]
    c.path(floor, closed=True, fill="#F3F4F6", color="muted", width=0.6)
    for V in (0.05, 0.1, 0.2, 0.4):
        c.segment(place(V, T0, P0), place(V, T1, P0), color="light", width=0.6)
        q = place(V, T0, P0)
        c.text((q[0], q[1] - 0.3), f"{V:g}", pos="center", gap=0)
    for T in (290, 300, 310, 320):
        a, b = place(V0, T, P0), place(V1, T, P0)
        c.segment(a, b, color="light", width=0.6)
        c.text((b[0] + 0.15, b[1] - 0.02), f"{T}", pos="right", gap=0)
    c.arrow(place(V0, T0, P0), (place(V0, T0, P0)[0], place(V0, T0, P1)[1] + 0.35), color="ink", width=0.8)
    for p in (40, 60, 80, 100):
        q = place(V0, T0, p)
        c.segment(q, (q[0] - 0.1, q[1]), color="ink", width=0.8)
        c.text((q[0] - 0.18, q[1]), f"{p}", pos="left", gap=0)
    # the net, from the back to the front
    n = len(rows[0][1])
    for (Ta, a), (Tb, b) in reversed(list(zip(rows, rows[1:]))):
        for i in range(n - 1):
            flat = NL <= i < NL + NF and Tb <= CRITICAL["CO2"][0] + 1e-3
            quad = [place(a[i][0], Ta, a[i][1]), place(a[i + 1][0], Ta, a[i + 1][1]), place(b[i + 1][0], Tb, b[i + 1][1]), place(b[i][0], Tb, b[i][1])]
            if NL <= i < NL + NF and not flat:
                continue
            c.path(quad, closed=True, fill="#8FBCE6" if flat else "#F6E3C5" if Ta > 304 else "#E9EEF5", color="#B8C0CB", width=0.35)
    for T, a in rows:
        if T in (302.4, 303.8):
            continue
        col = HEAT if T > 304.2 else "ink" if T > 304 else WORK
        c.path([place(V, T, p) for V, p in a], color=col, width=1.3 if T in (T0, T1) or 304 < T < 304.2 else 0.8)
    edge = [r[1][NL] for r in rows if r[0] < 304.2], [r[1][NL + NF] for r in rows if r[0] < 304.2]
    for side in edge:
        c.path([place(V, T, p) for (V, p), (T, _) in zip(side, rows)], color="ink", width=1.0, dash="dashed")
    tc, pc, vc, _ = CRITICAL["CO2"]
    q = place(vc, tc, pc)
    c.circle(q, 0.09, n=24, fill="ink", color=None)
    c.segment(q, (7.7, 8.0), color="muted", width=0.6)
    words(c, 7.8, 8.0, "critical point", pos="right")
    words(c, 0.1, 8.85, "pressure in bar", "mutedtext", pos="right")
    words(c, 5.2, 0.35, "volume of one mole in L")
    words(c, 11.2, 1.7, "temperature", pos="right")
    words(c, 11.2, 1.25, "in K", pos="right")
    words(c, place(0.4, T1, 60)[0] + 0.1, place(0.4, T1, 56)[1], "48.1 °C", HEAT, pos="right")
    words(c, place(0.12, T0, 45)[0], place(0.12, T0, 45.3)[1], "13.1 °C", WORK)
