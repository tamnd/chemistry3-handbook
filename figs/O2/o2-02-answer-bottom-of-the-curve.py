"""O2, Chapter 2, fig:add-answer-curve. The speed of the hydration against the pH, with the numbers of the problem: k+ = 5,000 kw and k- = 300 k+."""

from _o2_02 import FULL, ROUTE, cross, figure, math, page, say

H = 3.4
WATER = "#6B7280"


@figure("o2-02-answer-bottom-of-the-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph with the pH from 0 to 14 and powers of ten from 0.01 to 1,000,000 for the speed in parts of the speed with water alone. The part of the acid falls by ten for each unit, the "
            "part of the base rises by ten for each unit, and the part of water is a flat line at 1. The sum is a wide valley. The lines cross the flat one at pH 3.7 and 7.8.")
def curve(c):
    page(c, FULL, H)
    x = lambda p: 1.75 + 0.8 * p
    y = lambda k: 2.35 + 0.93 * math.log10(k)
    acid, base = (lambda p: 5000 * 10**-p), (lambda p: 5000 * 300 * 10 ** (p - 14))
    low = -1.3
    for e in range(-1, 7):
        c.segment((x(0), y(10.0**e)), (x(14), y(10.0**e)), color="light", width=0.6)
        c.text((x(0) - 0.12, y(10.0**e)), f"$10^{{{e}}}$" if e not in (0, 1) else "$1$" if e == 0 else "$10$", pos="left", gap=0, size="footnotesize")
    for p in range(0, 15, 2):
        c.segment((x(p), y(10**low)), (x(p), y(10**low) - 0.1), width=0.5)
        c.text((x(p), y(10**low) - 0.32), f"${p}$", size="footnotesize")
    c.segment((x(0), y(10**low)), (x(14), y(10**low)), width=0.6)
    c.segment((x(0), y(1)), (x(14), y(1)), color=WATER, width=1.0)
    pa, pb = math.log10(5000) - low, 14 - math.log10(1.5e6) + low
    c.segment((x(0), y(acid(0))), (x(pa), y(acid(pa))), color=ROUTE["acid"], width=1.0)
    c.segment((x(pb), y(base(pb))), (x(14), y(base(14))), color=ROUTE["base"], width=1.0)
    c.path([(x(p / 20), y(1 + acid(p / 20) + base(p / 20))) for p in range(281)], width=2.0)
    for p in (math.log10(5000), 14 - math.log10(1.5e6)):
        c.segment((x(p), y(1)), (x(p), y(10**low)), color="muted", width=0.7, dash="dashed")
        c.text((x(p) + 0.1, y(10**low) + 0.24), f"${p:.1f}$", pos="right", gap=0, size="footnotesize")
    say(c, x(2.1), y(400), "the acid", pos="right", colour=ROUTE["acid"])
    say(c, x(9.8), y(400), "the base", pos="left", colour=ROUTE["base"])
    say(c, x(5.75), y(1) + 0.35, "water alone")
    c.text((x(7), 0.25), r"\strut pH")
    c.text((0.35, y(300)), r"\rotatebox{90}{speed, in parts of $k_\mathrm{w}$}")
