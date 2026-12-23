"""Q1, Chapter 9, fig:nud-check-use. For a check: four pairs of levels with their gap and their coupling."""

from _q1_09 import FULL, GREY, INK, KINETIC, TOTAL, level, page, text

from chb.figlib import figure

H = 2.5
CASES = (("A", 2.0, 0.1), ("B", 0.0, 0.05), ("C", 0.5, 0.05), ("D", 0.1, 0.1))
assert [round(b / d, 2) if d else None for _, d, b in CASES] == [0.05, None, 0.1, 1.0]


@figure("q1-09-check-can-i-use-it", size=(FULL, H), kind="energy-profile",
        alt="Four pairs of levels in one scale of energy. A has a gap of 2 eV and a coupling of 0.1 eV. B has two equal levels and a coupling of 0.05 eV. C has a gap of 0.5 eV and a coupling of 0.05 eV. D has a gap of 0.1 eV and a coupling of 0.1 eV. A short bar beside the levels has the length of the coupling.")
def use(c):
    page(c, FULL, H)
    k = 1.75
    for i, (name, d, b) in enumerate(CASES):
        x0 = 0.35 + 3.35 * i
        level(c, x0, x0 + 1.7, 2.1, TOTAL, 2.0)
        level(c, x0, x0 + 1.7, 2.1 + max(k * d, 0.07), GREY if d else TOTAL, 2.0)
        c.segment((x0 + 2.1, 2.1), (x0 + 2.1, 2.1 + k * b), color=KINETIC, width=4.0)
        text(c, x0 + 1.4, 1.5, f"gap {d:g} eV" if d else "gap zero", INK)
        text(c, x0 + 1.4, 1.0, f"coupling {b:g} eV", KINETIC)
        text(c, x0 + 1.4, 0.4, name, INK)
