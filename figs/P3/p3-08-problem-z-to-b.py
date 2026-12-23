"""P3, Chapter 8, fig:fug-problem-z. pV/(RT) of nitrogen up to 20 bar at five temperatures."""

from _p3_08 import LOW, WARM, R, look, page, physics, words

from chb.figlib import FULL, figure

W = 0.9 * FULL
WANT = {200: 0.957, 250: 0.984, 300: 0.996, 350: 1.002, 400: 1.006}


@figure("p3-08-problem-z-to-b", size=(W, 3.2), aspect="auto", kind="graph",
        alt="pV/(RT) of nitrogen from 0 to 20 bar. Five straight lines leave from 1. At 20 bar they are at 0.957 for 200 K, 0.984 for 250 K, 0.996 for 300 K, 1.002 for 350 K and 1.006 for 400 K.")
def lines(c):
    page(c, W, 3.2)
    f = physics.Frame(c, (0, 20), (0.95, 1.01), box=(1.4, 1.1, 10.3, 7.2))
    ys = [0.95 + 0.002 * k for k in range(31)]
    for y in ys:
        c.segment(tuple(f(0, y)), tuple(f(20, y)), color="light", width=0.6)
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20), yticks=(0.95, 0.96, 0.97, 0.98, 0.99, 1.0, 1.01), yticklabels=["0.95", "0.96", "0.97", "0.98", "0.99", "1.00", "1.01"])
    for (T, want), col in zip(WANT.items(), WARM):
        z = 1 + look(LOW["N2"], T) / 1000 * 20 / (R * T)
        assert abs(z - want) < 0.0009, (T, z)
        c.segment(tuple(f(0, 1)), tuple(f(20, z)), color=col, width=1.8)
        words(c, 10.45, f(0, z)[1], f"{T} K", col, pos="right")
    words(c, 0.1, 7.65, r"$pV_\mathrm{m}/(RT)$", "mutedtext", pos="right")
    words(c, 5.85, 0.35, "pressure in bar")
