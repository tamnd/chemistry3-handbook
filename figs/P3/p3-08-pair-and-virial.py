"""P3, Chapter 8, fig:fug-pair. The energy of a pair of nitrogen molecules (Lennard-Jones, fitted) and the B that follows from it. The moving
figure is interactive/pair-and-virial."""

import math

from _p3_08 import HEAT, LOW, WORK, dot, line, look, page, physics, rect, tint, words

from chb.figlib import FULL, figure

DEPTH, SIZE = 97.0, 0.372                      # K and nm


def pair(r):
    x = (SIZE / r) ** 6
    return 4 * DEPTH * (x * x - x)


def virial(T, h=0.001):
    """B in cm3/mol: 2 pi N_A times the integral of (1 - exp(-E/kT)) r^2, with a tail to infinity."""
    s, r = 0.0, h / 2
    while r < 4:
        e = pair(r) / T
        s += (1 - (math.exp(-e) if e < 600 else 0.0)) * r * r * h
        r += h
    s -= 4 * DEPTH * SIZE ** 6 / (3 * 4 ** 3) / T
    return 2 * math.pi * 602.214 * s


@figure("p3-08-pair-and-virial", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Left: the energy of two molecules against their distance. It is steep and positive below 0.37 nm, has a valley 97 K deep at 0.42 nm and comes back to zero near 1 nm. "
            "Right: the second virial coefficient against temperature. The curve goes from -110 at 120 K through zero near 325 K to +29 at 1000 K, and the points lie on it.")
def both(c):
    page(c, FULL, 3.0)
    a = physics.Frame(c, (0.3, 1.0), (-120, 120), box=(1.2, 1.1, 5.9, 6.6))
    b = physics.Frame(c, (0, 1000), (-120, 60), box=(8.2, 1.1, 13.0, 6.6))
    a.axes("", "", "", "", xticks=(0.4, 0.6, 0.8, 1.0), yticks=(-100, -50, 0, 50, 100), xticklabels=["0.4", "0.6", "0.8", "1.0"])
    b.axes("", "", "", "", xticks=(0, 200, 400, 600, 800, 1000), yticks=(-100, -50, 0, 50))
    for f, x1 in ((a, 1.0), (b, 1000)):
        c.segment(tuple(f(f.xr[0], 0)), tuple(f(x1, 0)), color="ink", width=0.8)
    low = SIZE * 2 ** (1 / 6)
    assert abs(pair(low) + DEPTH) < 1e-6 and round(low, 2) == 0.42
    rect(c, *a(0.3, -120), *a(SIZE, 120), tint(HEAT, 0.88), None)
    rect(c, *a(SIZE, -120), *a(1.0, 0), tint(WORK, 0.9), None)
    line(c, a, [(0.36 + 0.64 * k / 1500, pair(0.36 + 0.64 * k / 1500)) for k in range(1501)], "ink", 1.8)
    words(c, *a(0.39, 75), "push", HEAT, pos="right")
    words(c, *a(0.72, -45), "pull", WORK)
    Ts = [115 + 885 * (k / 60) ** 1.5 for k in range(61)]
    line(c, b, [(T, virial(T)) for T in Ts], "ink", 1.8)
    for T in (120, 140, 170, 200, 250, 300, 350, 400, 500, 600, 700, 800, 900, 1000):
        B = look(LOW["N2"], T)
        assert abs(B - virial(T)) < 2, (T, B, virial(T))
        dot(c, b(T, B), WORK, 0.08)
    words(c, 0.1, 7.15, r"$E/k_\mathrm{B}$ \strut in K", "mutedtext", pos="right")
    words(c, 7.0, 7.15, r"$B$ in cm³/mol", "mutedtext", pos="right")
    words(c, 3.6, 0.35, "distance in nm")
    words(c, 10.6, 0.35, "temperature in K")
