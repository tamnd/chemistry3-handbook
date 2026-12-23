"""A2, Chapter 2, fig:mas-half. The peaks of benzene from 37 to 40.1 with their half numbers, from the record of Empa."""

from _a2_02 import FULL, STRUT, figure, mass, page, record


@figure("a2-02-problem-half-number", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="A piece of the mass spectrum of benzene from 36.8 to 40.2. The tallest bar here is at 39.02. Smaller ones stand at 37.01, "
            "38.01 and 40.03, and three small ones at half numbers: 37.51, 38.52 and 39.52.")
def half(c):
    page(c, FULL, 2.6)
    near = [(m, h) for m, h in record("BENZENE") if 36.8 < m < 40.2]
    most = max(h for _, h in near)
    s = mass(c, (0.5, 13.0, 1.3, 5.6), [(m, 100 * h / most) for m, h in near], 36.7, 40.4, (37, 37.5, 38, 38.5, 39, 39.5, 40), width=3.4)
    for m, h in near:
        s.name(m, h / most, f"{m:.2f}", dx=-0.42 if h < 0.01 * most and m < 38 else 0)
