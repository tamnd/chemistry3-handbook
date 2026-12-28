"""Q2, Chapter 4, fig:min-length-name. The curve of a bond, its lowest vibration, and two lengths. The form of the curve is right, and the swing is drawn too wide."""
from _q2_04 import FORCE, FULL, HYBRID, STRUT, box, figure, lines, math, np, page, tint


@figure("q2-04-measured-length-has-a-name", size=(FULL, 2.8), kind="graph",
        alt="A valley that is steep on the left and flat on the right, with a level a little above the bottom. A grey hill on the level shows where the nuclei are. Its middle lies to the right of the lowest point. Two dashed lines go down: the lowest point, 112.83 pm, and the mean over the swing, a little longer. The example is carbon monoxide.")
def drawing(c):
    page(c, FULL, 2.8)
    a, d, x0, y0 = 0.42, 5.4, 4.2, 1.75                       # a Morse curve with few levels, so that the swing can be seen
    lam = 4.5
    x = np.linspace(-1.75, 7.2, 300)
    v = d * (1 - np.exp(-a * x)) ** 2
    c.path([(x0 + p, y0 + q) for p, q in zip(x, v, strict=True) if q < 5.0], color="ink", width=2.0)
    level = d * (1 - (1 - 0.5 / lam) ** 2)
    turn = [-math.log(1 + s * math.sqrt(level / d)) / a for s in (1, -1)]
    z = 2 * lam * np.exp(-a * x)
    rho = np.exp(-z) * z ** (2 * lam - 1)
    mean = float((x * rho).sum() / rho.sum())
    assert mean > 0.25
    hill = [(x0 + p, y0 + level + 1.5 * q) for p, q in zip(x, rho / rho.max(), strict=True) if q > 0.004]
    c.polygon([(hill[0][0], y0 + level), *hill, (hill[-1][0], y0 + level)], color=None, fill=tint("#6B7280", 0.7))
    c.segment((x0 + turn[0], y0 + level), (x0 + turn[1], y0 + level), color=HYBRID, width=1.6)
    c.segment((x0, y0), (x0, 0.95), color="ink", width=1.1, dash="dashed")
    c.segment((x0 + mean, y0 + level + 1.5), (x0 + mean, 0.95), color=FORCE, width=1.1, dash="dashed")
    c.point((x0, y0), color="ink", r=2.6)
    c.text((x0 - 0.12, 0.72), STRUT + "lowest point", pos="left", gap=0)
    c.text((x0 - 0.12, 0.28), STRUT + "112.83 pm", pos="left", gap=0)
    c.text((x0 + mean + 0.1, 0.72), STRUT + "mean over the swing", pos="right", gap=0, color=FORCE)
    c.text((x0 + mean + 0.1, 0.28), STRUT + "a little longer", pos="right", gap=0, color=FORCE)
    c.text((x0 + turn[1] + 0.35, y0 + level - 0.02), STRUT + "lowest vibration", pos="right", gap=0, color=HYBRID)
    lines(c, 1.35, y0 + level + 1.3, "grey: where", "the nuclei are", color="muted")
    lines(c, 11.4, 1.2, "carbon monoxide;", "the swing is drawn", "too wide", color="muted")
