"""A2, Chapter 9, fig:exh-chair. The rate of the flip of cyclohexane against the temperature, and the rate at which its lines melt."""

from _a2_09 import FULL, GREY, PROTON, STRUT, WRONG, axes, figure, math, np, page

KB, H, R, HILL, APART = 1.380649e-23, 6.62607015e-34, 8.314463, 43.0e3, 29.0


def rate(celsius):
    t = celsius + 273.15
    return KB * t / H * math.exp(-HILL / (R * t))


MELT = math.pi * APART / math.sqrt(2)
COLD = min(np.arange(-100, 40, 0.1), key=lambda t: abs(math.log(rate(t) / MELT)))
assert round(COLD) == -66 and round(MELT) == 64 and round(rate(25) / 1e5, 1) == 1.8


@figure("a2-09-chair-flip-lines", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A rising curve of the rate against the temperature from minus 100 to 40 degrees, on a scale where each step is a factor of ten, from 0.1 to a million. A dashed "
            "line at 64 per second cuts it at minus 66 degrees. Under the line two signals are seen, above it one. At 25 degrees a point stands at 180 000.")
def chair(c):
    page(c, FULL, 2.9)
    at = axes(c, (1.6, 13.0, 1.15, 6.6), (-100, 40), (-1, 6), range(-100, 41, 20), range(-1, 7), "temperature in °C", "flips in a second",
              ywords=["0.1", "1", "10", "100", "1000", "$10^4$", "$10^5$", "$10^6$"], xwords=[f"${t}$" for t in range(-100, 41, 20)])
    c.path([at(t, math.log10(rate(t))) for t in np.linspace(-98, 40, 139)], color=PROTON, width=1.5)
    c.segment(at(-100, math.log10(MELT)), at(40, math.log10(MELT)), color=WRONG, width=1.1, dash="dashed")
    c.segment(at(COLD, -1), at(COLD, math.log10(MELT)), color=GREY, width=0.8, dash="dotted")
    c.point(at(COLD, math.log10(MELT)), color=WRONG, r=2.4)
    c.point(at(25, math.log10(rate(25))), color=PROTON, r=2.4)
    c.text((at(25, 0)[0] - 0.15, at(0, math.log10(rate(25)))[1] + 0.35), STRUT + "25 °C: 180\\,000", pos="left", gap=0)
    c.text((at(COLD, 0)[0] + 0.15, at(0, -0.4)[1]), STRUT + "$-66$ °C", pos="right", gap=0, color="mutedtext")
    c.text((at(38, 0)[0], at(0, math.log10(MELT))[1] - 0.3), STRUT + "64 per second", pos="left", gap=0, color=WRONG)
    for up, n in ((0.75, 2), (3.2, 1)):
        y = at(0, up)[1]
        x = at(-14 if n == 2 else -88, 0)[0]
        c.segment((x - 0.7, y), (x + 0.7, y), color="ink", width=0.5)
        for dx in ((-0.25, 0.25) if n == 2 else (0,)):
            u = np.linspace(-0.45, 0.45, 61)
            c.path([(x + dx + a, y + 0.7 / (1 + (a / 0.035) ** 2)) for a in u], color=PROTON, width=1.0)
        c.text((x + 0.85, y + 0.25), STRUT + ("two lines" if n == 2 else "one line"), pos="right", gap=0)
