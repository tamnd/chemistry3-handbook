"""P3, Chapter 8, fig:fug-always-smaller. Where pV/(RT) of nitrogen is below and above 1, from the measured volumes."""

from _p3_08 import HEAT, LINES, LOW, WORK, R, crossing, dot, line, page, physics, smooth, tint, words

from chb.figlib import FULL, figure

W = 0.95 * FULL


def border(T):
    """The pressure at which pV/(RT) goes through 1 on the way up."""
    rows = [(p, p * v / (R * T) - 1) for p, v, _ in LINES["N2", T] if p >= 20]
    p, z = next((a, b) for a, b in zip(rows, rows[1:]) if a[1] < 0 <= b[1])
    return p[0] - p[1] * (z[0] - p[0]) / (z[1] - p[1])


@figure("p3-08-misconception-real-gas-is-always-smaller", size=(W, 2.8), aspect="auto", kind="graph",
        alt="A map of temperature from 150 to 450 K and pressure from 0 to 500 bar for nitrogen. A line through nine points stays near 270 bar up to 175 K and then falls to zero at the Boyle temperature, 325 K. Below "
            "the line the gas is smaller than an ideal one, above it larger. At 25 degrees the line stands at 83 bar.")
def winners(c):
    page(c, W, 2.8)
    f = physics.Frame(c, (150, 450), (0, 500), box=(1.2, 1.1, 12.2, 6.4))
    boyle = crossing(LOW["N2"], 1)[0]
    spots = [(T, border(T)) for T in (150, 175, 200, 225, 250, 275, 298.15, 310)]
    assert (round(spots[0][1]), round(spots[6][1]), round(boyle)) == (271, 83, 325), (spots, boyle)
    pts = smooth(*zip(*spots, (boyle, 0)))
    c.path([tuple(f(150, 0)), *[tuple(f(*q)) for q in pts]], closed=True, fill=tint(WORK, 0.8), color=None)
    c.path([tuple(f(450, 0)), tuple(f(450, 500)), tuple(f(150, 500)), *[tuple(f(*q)) for q in pts]], closed=True, fill=tint(HEAT, 0.88), color=None)
    f.axes("", "", "", "", xticks=(150, 200, 250, 300, 350, 400, 450), yticks=(0, 100, 200, 300, 400, 500), grid=False)
    line(c, f, pts, "ink", 2.0)
    c.segment(tuple(f(298.15, 0)), tuple(f(298.15, 500)), color="ink", width=0.8, dash="dashed")
    words(c, f(298.15, 0)[0] + 0.12, 6.05, "25 °C", pos="right")
    words(c, *f(205, 100), "smaller than ideal", WORK)
    words(c, *f(385, 260), "larger than ideal", HEAT)
    for q in spots:
        dot(c, f(*q), "ink", 0.075)
    dot(c, f(boyle, 0), "ink", 0.12)
    words(c, f(boyle, 0)[0] + 0.15, f(0, 0)[1] + 0.35, "Boyle temperature", pos="right")
    words(c, 0.1, 6.85, "pressure in bar", "mutedtext", pos="right")
    words(c, 6.7, 0.35, "temperature in K")
