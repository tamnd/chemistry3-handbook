"""T1, Chapter 8, Section 5. Pressure against volume for one kilogram of air: in one go, and in three steps with cooling."""


from _t1 import ENERGY, page, tint, words
from _t1_08 import MASS, WATER, plot

from chb.figlib import BACK, FULL, figure

H = 3.0
R, CP, T0 = 8.314 / 28.97, 1.0045, 293.15              # kJ/(kg K)
K = R / CP


def volume(p, t):
    return R * t / (100 * p)                           # m^3/kg, p in bar


def way_up(p0, p1, n=60):
    """The points of a way without heat from p0 to p1, which begins at T0."""
    return [(volume(p, T0 * (p / p0) ** K), p) for p in (p0 * (p1 / p0) ** (i / n) for i in range(n + 1))]


def work(p0, p1):
    return CP * T0 * ((p1 / p0) ** K - 1)


ONE, THREE = work(1, 8), 3 * work(1, 2)
assert (f"{ONE:.0f}", f"{THREE:.0f}") == ("239", "193") and round(volume(1, T0), 3) == 0.841


def area(points):
    """The area between a way and the axis of the pressure, in kJ: the second way to the same number."""
    return sum(100 * (v + w) / 2 * (q - p) for (v, p), (w, q) in zip(points, points[1:]))


assert abs(area(way_up(1, 8, 4000)) - ONE) < 0.1


@figure("t1-08-compress-in-steps", size=(FULL, H), kind="graph",
        alt="Pressure from 1 to 8 bar against the volume of one kilogram of air. The curve for one go lies on the right. The way in three steps goes from 1 to 2 bar, back to a smaller volume by cooling, from 2 to 4 bar, back again, and from 4 to 8 bar. The area between the two is the work that is saved: 239 becomes 193 kilojoules for one kilogram.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.25, 11.6, 6.4), (0, 0.9), (0, 8.5), (0, 0.2, 0.4, 0.6, 0.8), (0, 1, 2, 4, 8), "Volume of one kilogram, m³", "Pressure, bar",
              tick=lambda v: f"{v:g}")
    one = way_up(1, 8)
    legs = [way_up(1, 2), way_up(2, 4), way_up(4, 8)]
    steps = [p for leg in legs for p in leg]
    c.path([at(*p) for p in [(0, 1), *steps, (0, 8)]], closed=True, color=None, fill=tint(WATER, 0.85), layer=BACK)
    start = next(i for i, p in enumerate(one) if p[1] >= 2 - 1e-9)
    c.path([at(*p) for p in [*one[start:], *reversed([p for leg in legs[1:] for p in leg])]], closed=True, color=None, fill=tint(ENERGY, 0.6), layer=BACK)
    c.path([at(*p) for p in one], color=ENERGY, width=2.0)
    for leg in legs:
        c.path([at(*p) for p in leg], color=WATER, width=2.0)
    for a, b in zip(legs, legs[1:]):
        c.arrow(at(*a[-1]), at(*b[0]), color=MASS, width=1.4)
    end = (volume(8, T0), 8)
    c.arrow(at(*legs[-1][-1]), at(*end), color=MASS, width=1.4)
    words(c, at(0.36, 0)[0], at(0, 5.1)[1], [f"in one go: {ONE:.0f} kJ/kg"], pos="right", colour=ENERGY)
    words(c, at(0.05, 0)[0], at(0, 1.5)[1], f"three steps: {THREE:.0f} kJ/kg", pos="right", colour=WATER)
    p = at(0.29, 3.5)
    c.arrow((at(0.5, 0)[0], at(0, 3.75)[1]), p, color="mutedtext", width=0.8)
    words(c, at(0.51, 0)[0], at(0, 3.75)[1], "saved", pos="right")
    words(c, at(0.62, 0)[0], at(0, 7.3)[1], "level arrows: cooling to 20 °C", colour=MASS)
