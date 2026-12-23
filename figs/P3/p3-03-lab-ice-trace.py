"""P3, Chapter 3, fig:tab-lab-trace. The simulated readings of the lab with ice, with their two lines."""

import random

from _p3_03 import HEAT, STOCK, line, page, physics, words

from chb.figlib import FULL, figure

LEAK, ROOM, WARM, ICE, SCATTER, FILM = 0.25, 22.0, 200.0, 50.0, 0.05, 14.0


def run(seed=7):
    """The cup of water with its ice, in steps of half a second: the heat into the ice grows with its surface and with the temperature."""
    rng = random.Random(seed)
    T, m, C, t, out = 40.6, ICE, 4.18 * WARM, 0.0, []
    times = [*range(0, 181, 30), *range(195, 301, 15), *range(330, 781, 30)]
    while t <= 780:
        if t in times:
            out.append((int(t), round(T + rng.gauss(0, SCATTER), 1)))
        q = LEAK * (T - ROOM) * 0.5
        if t >= 180 and m > 1e-3:
            melt = min(m, FILM * T * (m / ICE) ** (2 / 3) * 0.5 / 333.5)
            E = C * T - melt * 333.5 - q
            C += 4.18 * melt
            T, m = E / C, m - melt
        else:
            T -= q / C
        t += 0.5
    return out


@figure("p3-03-lab-ice-trace", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Simulated temperature against time. It falls slowly from 40.6 to 39.7 degrees in 3 minutes, drops to about 16 within two minutes after the ice, and then climbs "
            "slowly to 16.4. Two lines meet the time 205 seconds at 39.5 and 15.6 degrees.")
def trace(c):
    page(c, FULL, 3.1)
    P = run()
    b, a = line([p for p in P if p[0] <= 180]), line([p for p in P if p[0] >= 420])
    tm = 205
    T1, T2 = b[0] * tm + b[1], a[0] * tm + a[1]
    L = 4.18 * (WARM * (T1 - T2) - ICE * T2) / ICE
    assert (round(T1, 1), round(T2, 1), round(L)) == (39.5, 15.6, 335), (T1, T2, L)
    f = physics.Frame(c, (0, 820), (10, 45), box=(1.2, 1.1, 13.0, 7.1))
    f.axes("", "", "", "", xticks=(0, 120, 240, 360, 480, 600, 720), yticks=(10, 20, 30, 40))
    c.segment(tuple(f(0, b[1])), tuple(f(300, b[0] * 300 + b[1])), color=STOCK, width=1.0, dash="dashed")
    c.segment(tuple(f(140, a[0] * 140 + a[1])), tuple(f(800, a[0] * 800 + a[1])), color=STOCK, width=1.0, dash="dashed")
    for t, y in P:
        c.circle(tuple(f(t, y)), 0.075, n=18, fill=HEAT, color=None)
    c.arrow(tuple(f(tm, T1)), tuple(f(tm, T2)), color="ink", width=1.8, both=True)
    c.segment(tuple(f(tm, 10)), tuple(f(tm, T2)), color="muted", width=0.8, dash="dotted")
    words(c, *(f(tm, 11.6) + (0.12, 0)), "205 s", "mutedtext", pos="right", size="footnotesize")
    words(c, *(f(300, T1) + (0.15, 0)), "39.5 °C", STOCK, pos="right")
    words(c, *(f(tm, 28) + (0.35, 0)), "the corrected fall, 23.9 K", pos="right")
    words(c, *f(600, 20.3), "the room warms the cup", STOCK)
    words(c, *(f(140, a[0] * 140 + a[1]) + (-0.12, 0)), "15.6 °C", STOCK, pos="left")
    words(c, *f(700, 42), "simulated", "mutedtext")
    c.text((0.1, 7.5), r"\strut temperature in °C", color="mutedtext", pos="right", gap=0)
    words(c, 7.1, 0.35, "time in seconds")
