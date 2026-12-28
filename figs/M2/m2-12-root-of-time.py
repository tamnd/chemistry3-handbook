"""The thickness of the layer against the time and against the root of the time."""

from _m2_making import *

HOURS = (0, 4, 16, 36, 64, 100)


@figure("m2-12-root-of-time", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs of the same six points, up to 27 micrometres at 100 hours. On the left the thickness stands against the time: the curve is steep at the start and gets flatter. On the right it stands against the root of the time: all points lie on a straight line through zero.")
def root(c):
    page(c, FULL, 2.6)
    y = lambda t: thick(t * HOUR) * 1e6
    at = plot(c, 1.0, 1.3, 5.0, 4.4, (0, 110), (0, 30), [0, 20, 40, 60, 80, 100], [0, 10, 20, 30], "time in h", "thickness in µm")
    c.path([at(108 * (k / 80) ** 2, y(108 * (k / 80) ** 2)) for k in range(81)], color=TEAL, width=2.2)
    for t in HOURS:
        c.circle(at(t, y(t)), 0.1, fill="white", color=TEAL, width=1.6)
    at = plot(c, 7.9, 1.3, 5.0, 4.4, (0, 11), (0, 30), [0, 2, 4, 6, 8, 10], [0, 10, 20, 30], r"root of the time in $\sqrt{\mathrm{h}}$", "thickness in µm", below=0.82)
    c.segment(at(0, 0), at(10.4, y(10.4**2)), color=TEAL, width=2.2)
    for t in HOURS:
        c.circle(at(math.sqrt(t), y(t)), 0.1, fill="white", color=TEAL, width=1.6)
    note(c, 1.0, 0.2, r"model with $D_\mathrm{eff} = 10^{-15}$ m²/s", "right")
