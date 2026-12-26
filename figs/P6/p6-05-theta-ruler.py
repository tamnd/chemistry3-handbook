"""P6, Chapter 5, fig:stp-ruler. The two temperatures of nine molecules on one ruler of powers of ten."""

from _p6_05 import ENERGY, FULL, GREY, MARK, ROOM, SMALL, TEX, THETA_R, THETA_V, WAY, log10, page, rect, tint, words

from chb.figlib import figure

ORDER = ("H2", "HD", "D2", "HI", "N2", "CO", "O2", "Cl2", "I2")


@figure("p6-05-theta-ruler", size=(FULL, 3.5), kind="graph",
        alt="Nine rows on a ruler from 0.01 to 10 thousand kelvin. Each row has a filled dot for the turning and an open ring "
            "for the shaking: hydrogen 85 and 5983, HD 64 and 5223, deuterium 43 and 4305, HI 9.2 and 3208, nitrogen 2.9 and "
            "3352, CO 2.8 and 3084, oxygen 2.1 and 2239, chlorine 0.35 and 798, iodine 0.054 and 307. A dashed line at 298 "
            "kelvin goes between the two groups.")
def f(c):
    page(c, FULL, 3.5)
    x0, k, y0, y1 = 1.5, 1.9, 1.35, 7.75

    def at(t):
        return x0 + k * (log10(t) + 2)

    assert all(THETA_R[g] < 100 and THETA_V[g] > 300 for g in ORDER)
    rect(c, at(0.01), y0, at(100), y1, color=None, fill=WAY, k=0.94, width=0.0)
    rect(c, at(300), y0, at(1e4), y1, color=None, fill=ENERGY, k=0.94, width=0.0)
    c.segment((at(0.01), y0), (at(1e4), y0), width=1.0)
    for n in range(-2, 5):
        c.segment((at(10.0**n), y0), (at(10.0**n), y0 - 0.12), width=0.8)
        words(c, at(10.0**n), y0 - 0.38, {-2: "0.01", -1: "0.1", 4: "10,000"}.get(n, str(10**max(n, 0))), size=SMALL)
        for m in range(2, 10):
            if n < 4:
                c.segment((at(m * 10.0**n), y0), (at(m * 10.0**n), y0 - 0.06), width=0.4)
    words(c, at(10), 0.4, r"temperature of the step, $\theta$ / K")
    c.segment((at(ROOM), y0), (at(ROOM), y1 + 0.1), color=GREY, width=1.0, dash="dashed")
    words(c, at(ROOM) - 0.15, y1 + 0.42, "a warm day, 298 K", size=SMALL, color=GREY)
    words(c, at(0.02), y1 + 0.42, "turning", color=WAY, pos="right")
    words(c, at(4000), y1 + 0.42, "shaking", color=ENERGY)
    for i, g in enumerate(ORDER):
        y = y1 - 0.42 - 0.68 * i
        words(c, 0.75, y, TEX[g])
        c.segment((at(THETA_R[g]), y), (at(THETA_V[g]), y), color=GREY, width=0.5)
        c.circle((at(THETA_R[g]), y), 0.11, color=WAY, width=0.8, fill=WAY, layer=MARK)
        c.circle((at(THETA_V[g]), y), 0.11, color=ENERGY, width=1.2, fill=tint(ENERGY, 0.95), layer=MARK)
        r = THETA_R[g]
        words(c, at(r) - 0.22, y + 0.02, f"{r:.0f}" if r > 20 else f"{r:.1f}" if r > 1 else f"{r:.2g}", pos="left", size=SMALL, color=WAY)
        words(c, at(THETA_V[g]) + (0.22 if g in ("I2", "Cl2", "O2") else -0.22), y + (0.02 if g in ("I2", "Cl2", "O2") else 0.22),
              f"{THETA_V[g]:.0f}", pos="right" if g in ("I2", "Cl2", "O2") else "left", size=SMALL, color=ENERGY)
