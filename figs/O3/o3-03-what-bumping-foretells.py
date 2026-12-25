"""O3, Chapter 3: what bumping foretells."""

from _o3_03 import TESTS
from _o3_03_draw import FULL, page, EMPTY_INK, FULL_INK, tint, words, figure


@figure("o3-03-what-bumping-foretells", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five rows, sorted by the overlap of the balls on top. Overlap in angstroms on the left, the hill in kilojoules "
            "per mole on the right: ethane 0.09 and 12.25, 1,1,1-trifluoroethane 0.26 and 13.60, methanol 0.29 and 4.46, "
            "1,1,1-trichloroethane 0.34 and 23.01, hexafluoroethane 0.50 and 16.57.")
def what_bumping_foretells(c):
    page(c, FULL, 2.7)
    rows = sorted((v[4] - v[3], v[0], n) for n, v in TESTS.items() if v[3])
    words(c, 5.4, 6.4, "overlap on top, Å", EMPTY_INK)
    words(c, 7.5, 6.4, "measured hill, kJ/mol", FULL_INK, pos="right")
    for k, (over, hill, name) in enumerate(rows):
        y = 5.35 - 1.12 * k
        words(c, 0.2, y + 0.3, name, pos="right")
        c.polygon([(6.75 - 5.2 * over, y), (6.75, y), (6.75, y + 0.6), (6.75 - 5.2 * over, y + 0.6)], fill=tint(EMPTY_INK, 0.55), color=EMPTY_INK, width=0.8)
        words(c, 6.6 - 5.2 * over, y + 0.3, f"{over + 1e-6:.2f}", EMPTY_INK, pos="left")
        c.polygon([(7.3, y), (7.3 + 0.21 * hill, y), (7.3 + 0.21 * hill, y + 0.6), (7.3, y + 0.6)], fill=tint(FULL_INK, 0.55), color=FULL_INK, width=0.8)
        words(c, 7.45 + 0.21 * hill, y + 0.3, f"{hill + 1e-6:.1f}", FULL_INK, pos="right")
    c.segment((6.75, 0.7), (6.75, 6.1), color="ink", width=0.7)
    c.segment((7.3, 0.7), (7.3, 6.1), color="ink", width=0.7)
    words(c, 6.9, 0.3, "the overlap grows downwards, the hills do not follow", "mutedtext")
