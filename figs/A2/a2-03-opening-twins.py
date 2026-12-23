"""A2, Chapter 3, fig:twp-opening. A sheet of paper with the two tallest bars of bromomethane, and nothing else."""

from _a2_03 import FULL, GREY, figure, mass, page, record


@figure("a2-03-opening-twins", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="A white sheet of paper with an axis from 90 to 100. Two bars stand on it: one at 94 with 100 percent, one at 96 "
            "with 97 percent. No name and no other mark is on the sheet.")
def opening_twins(c):
    page(c, FULL, 2.3)
    c.polygon([(2.75, 0.1), (10.95, 0.1), (10.95, 5.6), (2.75, 5.6)], color=None, fill="#D6D3D1")
    c.polygon([(2.6, 0.22), (10.8, 0.22), (10.8, 5.72), (2.6, 5.72)], color=GREY, width=0.8, fill="white")
    peaks = record("CH3BR", 90)
    s = mass(c, (3.6, 9.8, 1.45, 4.75), peaks, 90, 100, range(90, 101, 2), width=7, mark=False)
    for at, h in peaks:
        s.name(at, h / 100, f"{h:.0f}")
