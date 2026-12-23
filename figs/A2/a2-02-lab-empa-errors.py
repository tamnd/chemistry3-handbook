"""A2, Chapter 2, fig:mas-empa-errors. The error in ppm of eleven peaks of ethanal and propane against the mass."""

from _a2_02 import FULL, GREY, STRUT, exact, figure, page, record

SETS = (("ACETALDEHYDE", ("C2H2", "CHO", "C2H2O", "C2H3O", "C2H4O")), ("PROPANE", ("C2H3", "C2H5", "C3H3", "C3H5", "C3H7", "C3H8")))


@figure("a2-02-lab-empa-errors", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The error in ppm against the mass from 25 to 45 u. Five rings for ethanal lie above zero, from 34 at 26 u down to 12 at "
            "44 u. Six squares for propane lie below zero, between 14 and 20 below.")
def errors(c):
    page(c, FULL, 3.0)
    x0, x1, y0, k = 1.4, 12.9, 4.0, 0.075
    x = lambda m: x0 + (m - 24) / 22 * (x1 - x0)
    for v in (-20, 0, 20, 40):
        y = y0 + k * v
        c.segment((x0, y), (x1, y), color="ink" if v == 0 else GREY, width=0.9 if v == 0 else 0.35)
        c.text((0.85, y), STRUT + (f"$+{v}$" if v > 0 else f"${v}$"), color="mutedtext")
    for m in range(24, 47, 4):
        c.segment((x(m), 1.55), (x(m), 1.68), color="ink", width=0.7)
        c.text((x(m), 1.2), STRUT + str(m), color="mutedtext")
    c.segment((x0, 1.55), (x1, 1.55), color="ink", width=0.7)
    for j, (name, ions) in enumerate(SETS):
        peaks = [m for m, _ in record(name)]
        for f in ions:
            m = exact(f, True)
            got = min(peaks, key=lambda p: abs(p - m))
            y = y0 + k * 1e6 * (got - m) / m
            if j == 0:
                c.circle((x(m), y), 0.13, n=30, color="ink", fill="white", width=1.6)
            else:
                c.polygon([(x(m) - 0.12, y - 0.12), (x(m) + 0.12, y - 0.12), (x(m) + 0.12, y + 0.12), (x(m) - 0.12, y + 0.12)], color="ink", fill="#475569", width=0.8)
    c.text((x(34.5), y0 + k * 28), STRUT + "ethanal: too heavy")
    c.text((x(34), y0 - k * 11), STRUT + "propane: too light")
    c.text((0.3, 7.3), STRUT + r"error $\Delta$ in ppm", pos="right", gap=0)
    c.text(((x0 + x1) / 2, 0.5), STRUT + "mass of the ion in u")
