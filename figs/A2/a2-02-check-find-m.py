"""A2, Chapter 2, fig:mas-find-m. Three measured spectra for the question: where is the molecular ion?"""

from _a2_02 import FULL, STRUT, figure, mass, page, record

CARDS = (("A", "FLUOROBENZENE", 30, 100, range(40, 101, 20)), ("B", "CHLOROBENZENE", 30, 118, range(40, 118, 20)), ("C", "CHCL3", 30, 125, range(40, 125, 20)))


@figure("a2-02-check-find-m", size=(FULL, 2.55), aspect="auto", kind="spectrum",
        alt="Three mass spectra with the letters A, B and C. A ends with a tall bar at 96. B has its tallest bar at 112 and one third "
            "of it at 114, and another tall bar at 77. C has tall bars at 83 and 85, a small one at 87, a group near 47, and bars of "
            "less than 3 percent near 118.")
def find_m(c):
    page(c, FULL, 2.55)
    for k, (letter, name, lo, hi, ticks) in enumerate(CARDS):
        x0 = 0.2 + 4.5 * k
        mass(c, (x0, x0 + 4.05, 1.2, 5.6), record(name, 0.8), lo, hi, ticks, width=1.8, mark=False)
        c.text((x0 + 0.2, 6.1), STRUT + r"\textbf{" + letter + "}", size="large")
