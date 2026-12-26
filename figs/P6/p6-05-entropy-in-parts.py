"""P6, Chapter 5, fig:stp-entropy-parts. The entropy of five gases at 25 degrees Celsius and 1 bar, in parts."""

from _p6_05 import (ENERGY, FULL, GREY, MANY, R, ROOM, SMALL, STORE, TEX, THETA_R, THETA_V, WATER_SHAKES, WATER_TURNS, WAY,
                    entropy_of_translation, hatch, log, page, pi, rect, s_shaking, s_turning, sqrt, words)

from chb.figlib import figure

MASS = {"He": 4.0026, "N2": 28.014, "O2": 31.998, "Cl2": 70.90, "H2O": 18.015}
WATER = R * (log(sqrt(pi) / 2 * sqrt(ROOM**3 / (WATER_TURNS[0] * WATER_TURNS[1] * WATER_TURNS[2]))) + 1.5)
WANT = {"He": (126.15, 0, 0, 0), "N2": (150.42, 41.18, 0, 0), "O2": (152.08, 43.88, 0.04, 9.13), "Cl2": (162.00, 58.65, 2.24, 0),
        "H2O": (144.91, 43.77, 0.03, 0)}


@figure("p6-05-entropy-in-parts", size=(FULL, 3.1), kind="graph",
        alt="Five bars in parts. Helium: flying 126.2 and nothing else. Nitrogen: 150.4 and turning 41.2. Oxygen: 152.1, 43.9 and "
            "9.1 of the electrons. Chlorine: 162.0, 58.7 and 2.2 of the shaking. Water: 144.9 and 43.8.")
def f(c):
    page(c, FULL, 3.1)
    x0, k, top = 1.5, 10.0 / 230, 6.55
    for s, color, a in (("flying", WAY, 1.5), ("turning", MANY, 4.0), ("shaking", ENERGY, 6.6), ("electrons", STORE, 9.2)):
        rect(c, a, 7.1, a + 0.42, 7.42, color=color, fill=color, k=0.65 if s != "electrons" else 0.3)
        if s == "turning":
            hatch(c, a, 7.1, a + 0.42, 7.42, color=color)
        words(c, a + 0.55, 7.26, s, pos="right", color=color)
    for i, (g, m) in enumerate(MASS.items()):
        y = top - 1.12 * i
        parts = [entropy_of_translation(m, ROOM, 1e5)]
        parts += [0, 0] if g == "He" else [WATER, sum(s_shaking(t) for t in WATER_SHAKES)] if g == "H2O" else [
            s_turning(THETA_R[g], 2), s_shaking(THETA_V[g])]
        parts.append(R * log(3) if g == "O2" else 0)
        assert all(abs(a - b) < 0.03 for a, b in zip(parts, WANT[g])), (g, parts)
        words(c, 0.75, y, TEX[g])
        x = x0
        for v, color, line in zip(parts, (WAY, MANY, ENERGY, STORE), (False, True, False, False)):
            if v < 0.02:
                continue
            rect(c, x, y - 0.32, x + k * v, y + 0.32, color=color, fill=color, k=0.65 if color != STORE else 0.3, width=0.6)
            if line:
                hatch(c, x, y - 0.32, x + k * v, y + 0.32, color=color)
            if v > 20:
                rect(c, x + k * v / 2 - 0.42, y - 0.18, x + k * v / 2 + 0.42, y + 0.18, color=None, fill="#FFFFFF", k=0.0, width=0.0)
                words(c, x + k * v / 2, y, f"{v:.1f}", size=SMALL, color=color)
            x += k * v
        words(c, x + 0.15, y, f"{sum(parts):.1f}", pos="right")
    c.segment((x0, 0.95), (x0, top + 0.5), width=0.9)
    c.segment((x0, 0.95), (13.1, 0.95), width=0.9)
    for v in (0, 50, 100, 150, 200, 250):
        c.segment((x0 + k * v, 0.95), (x0 + k * v, 0.85), width=0.8)
        words(c, x0 + k * v, 0.6, str(v), size=SMALL)
    words(c, 13.1, 0.2, "entropy in J/(K mol)", pos="left", size=SMALL, color=GREY)
