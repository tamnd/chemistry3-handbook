"""A2, Chapter 4, fig:frg-three-losses. Chloroethane, measured, with its taller peaks."""

from _a2_04 import FULL, figure, mass, page, put, record


@figure("a2-04-problem-three-losses", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of chloroethane with its formula. Bars at 26 with 17, 27 with 43, 28 with 42, 29 with 50, 49 with 20, 51 with 7, 63 "
            "with 5, 64 with 100 and 66 with 32.")
def chloro(c):
    page(c, FULL, 2.7)
    peaks = record("CHLOROETHANE", 5)
    s = mass(c, (0.3, 13.1, 1.25, 5.8), peaks, 22, 70, range(25, 71, 5), mark=False)
    for m, h in peaks:
        n = round(m)
        s.name(m, h / 100, str(n), dx={27: -0.15, 29: 0.15, 63: -0.1}.get(n, 0))
    put(c, "chloroethane", s.x(39), 4.4, 0.85)
