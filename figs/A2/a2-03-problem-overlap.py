"""A2, Chapter 3, fig:twp-overlap. The weak group of trichloromethane from 117 to 122, for a problem."""

from _a2_03 import FULL, STRUT, figure, group, mass, page


@figure("a2-03-problem-overlap", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Six small bars from 117 to 122 with the heights 1.10, 1.75, 1.29, 1.77, 0.27 and 0.51 on a scale from 0 to 2 "
            "percent.")
def problem_overlap(c):
    page(c, FULL, 2.35)
    peaks = group("CHCL3", *range(117, 123))
    s = mass(c, (2.2, 11.6, 1.35, 5.1), [(m, 50 * h) for m, h in peaks], 116, 123, range(117, 123), width=10, mark=False)
    c.segment((2.2, 1.35), (2.2, 5.1), color="ink", width=0.6)
    for v in (0, 1, 2):
        c.tick((2.2, s.y(v / 2)), (1, 0), length=5)
        c.text((2.05, s.y(v / 2)), STRUT + str(v), pos="left", gap=0, color="mutedtext")
    c.text((1.3, 5.5), STRUT + "percent", pos="right", gap=0)
    for m, h in peaks:
        s.name(m, h / 2, f"{h:.2f}")
