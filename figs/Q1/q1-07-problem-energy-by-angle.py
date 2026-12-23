"""Q1, Chapter 7, fig:gue-problem-angle. The energy of a mixture of two invented functions against the angle."""

from _q1_07 import NEAR, TOTAL, frame, math, np, page

from chb.figlib import figure

H = 2.9
E = lambda d: math.cos(math.radians(d)) ** 2 + 3 * math.sin(math.radians(d)) ** 2 + 1.5 * math.sin(math.radians(d)) * math.cos(math.radians(d))
_low = min(range(-90, 91), key=E)
assert _low == -18 and E(_low) == E(-18) and round(E(-18), 2) == 0.75 and round(E(72), 2) == 3.25 and abs(E(45) - 2.75) < 1e-9


@figure("q1-07-problem-energy-by-angle", size=(NEAR, H), kind="graph",
        alt="A smooth wave of the energy against the angle from minus 90 to 90 degrees. It is 3.0 at both ends, falls to 0.75 near minus 18 degrees, passes 1.0 at 0 degrees and rises to 3.25 near 72 degrees.")
def angle(c):
    page(c, NEAR, H)
    f = frame(c, (-90, 90), (0, 3.5), (1.3, 1.1, 11.6, 6.4))
    f.axes(r"\theta", r"E/\mathrm{eV}", xticks=range(-90, 91, 15), xticklabels=[f"{d}°".replace("-", "−") if d % 30 == 0 else "" for d in range(-90, 91, 15)], yticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], over=0.3)
    c.path([f(d, E(d)) for d in np.linspace(-90, 90, 361)], color=TOTAL, width=1.8)
