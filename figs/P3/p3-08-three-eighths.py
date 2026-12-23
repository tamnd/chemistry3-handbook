"""P3, Chapter 8, fig:fug-eighths. The number pV/(RT) at the critical point for eight gases."""

from _p3_08 import CRITICAL, HEAT, TEX, WORK, R, page, physics, rect, tint, words

from chb.figlib import FULL, figure

GASES = ("He", "H2", "N2", "Ar", "CH4", "CO2", "NH3", "H2O")


@figure("p3-08-three-eighths", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Eight bars for the measured number: helium 0.304, hydrogen 0.303, nitrogen 0.289, argon 0.290, methane 0.286, carbon dioxide 0.275, ammonia 0.246, water 0.229. "
            "A line for van der Waals at 0.375 lies above all of them, and one for Peng and Robinson at 0.307 lies just above the first.")
def eighths(c):
    page(c, FULL, 2.8)
    f = physics.Frame(c, (0, 8), (0, 0.4), box=(1.1, 0.9, 10.0, 6.4))
    f.axes("", "", "", "", xticks=(), yticks=(0, 0.1, 0.2, 0.3, 0.4))
    for k, g in enumerate(GASES):
        T, p, V, _ = CRITICAL[g]
        z = p * V / (R * T)
        a, b = f(k + 0.17, 0), f(k + 0.83, z)
        rect(c, a[0], a[1], b[0], b[1], tint(WORK, 0.75), WORK, 0.8)
        words(c, (a[0] + b[0]) / 2, b[1] - 0.3, f"${z:.3f}$")
        words(c, (a[0] + b[0]) / 2, 0.5, TEX[g])
        assert z < 0.307
    for z, name, col in ((0.375, "van der Waals", HEAT), (0.307, "Peng and Robinson", "#B45309")):
        c.segment(tuple(f(0, z)), tuple(f(8, z)), color=col, width=1.6, dash="solid" if z > 0.35 else "dashed")
        words(c, 10.12, f(0, z)[1] + 0.2, name, col, pos="right")
        words(c, 10.12, f(0, z)[1] - 0.24, f"${z}$", col, pos="right")
    c.text((0.1, 6.75), r"$pV_\mathrm{m}/(RT)$ \strut at the critical point", color="mutedtext", pos="right", gap=0)
