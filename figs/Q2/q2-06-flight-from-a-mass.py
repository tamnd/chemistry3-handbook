"""Q2, Chapter 6, fig:ens-flight. The entropy of flight against the mass on a scale with equal factors."""

from _q2_06 import FLY, FULL, GREY, SMALL, R, figure, graph, log, log10, num, page, ring, words

H = 3.1
GASES = (("H$_2$", 2.016, "above"), ("He", 4.0026, "above"), ("CH$_4$", 16.043, "above"), ("Ne", 20.180, "below"), ("N$_2$", 28.0061, "above"),
         ("Ar", 39.95, "below"), ("butane", 58.12, "above"))
assert abs(num.flight(28.0061) - 150.42) < 0.005 and abs(1.5 * R * log(2) - 8.64) < 0.01


@figure("q2-06-flight-from-a-mass", size=(FULL, H), kind="graph",
        alt="A straight line on a mass axis with equal factors from 2 to 64 u. Hydrogen has 117.5, helium 126.2, methane 143.5, neon 146.3, nitrogen 150.4, argon 154.8 "
            "and butane 159.5 joules per kelvin and mole. Each doubling of the mass adds 8.6.")
def f(c):
    page(c, H)
    ticks = (2, 4, 8, 16, 32, 64)
    g = graph(c, (1.5, 1.35, 12.9, 6.9), (0.2, 1.95), (110, 170), [log10(t) for t in ticks], [110, 120, 130, 140, 150, 160, 170],
              "mass of the molecule in u, equal factors", r"$S_\mathrm{fly}$ in J/(mol K) at 298.15 K and 1 bar", xticklabels=[str(t) for t in ticks])
    c.path([g(x / 100, num.flight(10 ** (x / 100))) for x in range(22, 190, 2)], color=FLY, width=1.8)
    for s, m, pos in GASES:
        v = num.flight(m)
        p = g(log10(m), v)
        ring(c, p, color=FLY)
        words(c, p[0] + (-0.1 if pos == "above" else 0.15), p[1] + (0.38 if pos == "above" else -0.36), f"{s} {v:.1f}",
              pos="left" if pos == "above" else "right", size=SMALL)
    a, b = g(log10(8), num.flight(8)), g(log10(16), num.flight(16))
    c.segment(a, (b[0], a[1]), color=GREY, width=0.9, dash="dashed")
    c.segment((b[0], a[1]), b, color=GREY, width=0.9, dash="dashed")
    words(c, b[0] + 0.12, (a[1] + b[1]) / 2 - 0.12, "+8.6 for twice the mass", pos="right", size=SMALL, color=GREY)
