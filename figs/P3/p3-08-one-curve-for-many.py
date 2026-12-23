"""P3, Chapter 8, fig:fug-one-curve. The law of corresponding states: six gases at 1.1, 1.2 and 1.5 of their critical temperatures."""

from _p3_08 import COL, CRITICAL, LINES, TEX, P, R, dot, page, physics, words

from chb.figlib import FULL, figure

GASES = ("Ar", "CH4", "N2", "CO2", "NH3", "H2O")
HUE = {"CO2": "#374151", "H2O": "#D97706"}      # argon and water have nearly the same colour in COL


def lines(gas, t):
    """The measured line of a gas at t critical temperatures: (p/pc, pV/(RT))."""
    T, p, _, _ = CRITICAL[gas]
    for (g, x), rows in LINES.items():
        if g == gas and abs(x / T - t) < 0.0005:
            return [(q / p, q * v / (R * x)) for q, v, _ in rows]
    raise ValueError(gas)


@figure("p3-08-one-curve-for-many", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="The number pV/(RT) against the reduced pressure from 0 to 3, in three groups. The group at 1.1 falls to about 0.4 and rises "
            "again, the one at 1.2 falls to about 0.5, the one at 1.5 to about 0.8. In each group the points lie close together, with ammonia and water at the edge. The dashed curves have the same form and lie up to 0.2 off.")
def one(c):
    page(c, FULL, 3.6)
    f = physics.Frame(c, (0, 3), (0.2, 1.05), box=(1.1, 1.1, 9.9, 8.3))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(0.2, 0.4, 0.6, 0.8, 1.0), yticklabels=["0.2", "0.4", "0.6", "0.8", "1.0"])
    for t in (1.1, 1.2, 1.5):
        for g in GASES:
            for x, z in lines(g, t):
                if x > 3.001:
                    continue
                dot(c, f(x, z), HUE.get(g, COL[g]), 0.065)
        vs = [0.4 * (60 / 0.4) ** (k / 500) for k in range(501)]
        pts = [(P(v, t), P(v, t) * v * 3 / (8 * t)) for v in vs]
        c.path([tuple(f(0, 1))] + [tuple(f(*q)) for q in reversed(pts) if 0 < q[0] <= 3], color="ink", width=1.0, dash="dashed")
    for y, t in ((0.43, "1.1"), (0.54, "1.2"), (0.8, "1.5")):
        words(c, *f(3.06, y), f"${t}$" + r" $T_\mathrm{c}$", pos="right")
    for k, g in enumerate(GASES):
        y = 8.0 - 0.55 * k
        dot(c, (12.2, y), HUE.get(g, COL[g]), 0.09)
        words(c, 12.45, y, TEX[g], pos="right")
    c.segment((10.0, 2.0), (10.7, 2.0), color="ink", width=1.0, dash="dashed")
    words(c, 10.85, 2.0, "van der Waals", pos="right")
    words(c, 0.1, 8.75, r"$pV_\mathrm{m}/(RT)$", "mutedtext", pos="right")
    words(c, 5.5, 0.35, r"$p/p_\mathrm{c}$")
