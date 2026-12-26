"""O3, Chapter 3: check size and pass."""

from _o3_03 import TESTS
from _o3_03_draw import FULL, page, axes, FULL_INK, measured, words, figure


@figure("o3-03-check-size-and-pass", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Five points. Across, the overlap on top in angstroms, upwards, the price for one hidden pair in kilojoules per "
            "mole. A at 0.09 and 4.1, B at 0.26 and 4.5, C at 0.29 and 4.5, D at 0.34 and 7.7, E at 0.50 and 5.5.")
def check_size_and_pass(c):
    page(c, FULL, 2.6)
    at = axes(c, (1.35, 12.9, 1.15, 5.9), (0, 0.6), (0, 9), [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [0, 2, 4, 6, 8], "overlap of the balls on top, Å", "price for one pair, kJ/mol")
    rows = sorted((v[4] - v[3], v[0] / v[1]) for v in TESTS.values() if v[3])
    for letter, (u, v) in zip("ABCDE", rows):
        p = at(u, v)
        measured(c, *p, colour=FULL_INK, r=0.1)
        words(c, p[0] + (-0.28 if letter == "B" else 0.28), p[1] + 0.22, letter)
