"""Q1, Chapter 6, fig:spi-problem-helium-three. The particles in the two kinds of helium, and the temperature below which each one flows without friction."""

from _q1_06 import INK, KINETIC, MOST, SQUARE, electron, math, page, text, tint

from chb.figlib import figure

H = 2.5
T = {4: 2.17, 3: 0.0025}
assert 860 < T[4] / T[3] < 870


@figure("q1-06-problem-helium-three", size=(MOST, H), kind="drawing",
        alt="Left two atoms. Helium 4 has two electrons, two protons and two neutrons. Helium 3 has two electrons, two protons and one neutron. Right a scale of temperature in factors of ten with helium 4 at 2.17 kelvin and helium 3 at 0.0025 kelvin.")
def helium(c):
    page(c, MOST, H)
    for y, n in ((4.7, 2), (2.0, 1)):
        x = 2.0
        c.circle((x, y), 1.1, n=80, color=SQUARE, fill=tint(SQUARE, 0.92), width=0.8)
        for s in (-1, 1):
            electron(c, x + s * 0.85, y + 0.35 * s, 0.16, SQUARE)
        spots = [(-0.17, 0.17, 1), (0.17, -0.17, 1), (0.17, 0.17, 0), (-0.17, -0.17, 0)][:2 + n]
        for a, b, p in spots:
            c.circle((x + a, y + b), 0.18, n=30, color=INK, fill=tint(KINETIC, 0.35) if p else "white", width=0.8)
            if p:
                c.text((x + a, y + b), "+", pos="center", size="scriptsize", gap=0)
        text(c, 3.3, y, "$^4$He" if n == 2 else "$^3$He", INK, "right", gap=2, size="normalsize")
    x, y0, y1 = 7.0, 0.75, 5.6
    Y = lambda t: y0 + (math.log10(t) + 3) * (y1 - y0) / 4
    c.path([(x, y0 - 0.2), (x, y1 + 0.2)], color=INK, width=0.8, arrow="->")
    for t, w in ((0.001, "0.001"), (0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")):
        c.tick((x, Y(t)), (1, 0))
        text(c, x, Y(t), w, INK, "left", gap=4)
    text(c, x, y1 + 0.2, "temperature, K", INK, "right", gap=5)
    for n, d in ((4, "solid"), (3, "dashed")):
        c.point((x, Y(T[n])), color=KINETIC, r=3)
        c.segment((x, Y(T[n])), (x + 0.9, Y(T[n])), color=KINETIC, width=1.0, dash=d)
        text(c, x + 0.9, Y(T[n]), f"$^{n}$He below {T[n]:g} K", KINETIC, "right", gap=3)
