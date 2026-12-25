"""O3, Chapter 2: ring behaves a little like alkene."""

from _o3_02_draw import FULL, page, FREE, LARGE_RING, lines, SMALL_RING, words, figure


@figure("o3-02-ring-behaves-a-little-like-alkene", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A line of energies from 600 to 780 kilojoules per mole with four marks: propane 626, cyclohexane 687, "
            "cyclopropane 750 and propene 752. Cyclopropane stands beside propene.")
def ring_behaves_a_little_like_alkene(c):
    page(c, FULL, 2.3)
    x = lambda e: 1.0 + 11.4 * (e - 600) / 180
    y = 2.4
    c.arrow((x(600), y), (x(782), y), color="ink", width=0.8)
    for e in range(600, 781, 20):
        c.tick((x(e), y), (0, 1), length=5)
        words(c, x(e), y - 0.35, f"{e}", "mutedtext")
    words(c, 6.7, 1.2, "energy given when the gas takes up one hydrogen ion, kJ/mol")
    for e, n, ink, dx, dy in ((626, "propane", FREE, 0, 1.1), (687, "cyclohexane", FREE, 0, 1.1), (750, "cyclopropane", SMALL_RING, -1.0, 1.1), (752, "propene", LARGE_RING, 0.9, 1.1)):
        c.circle((x(e), y), 0.1, fill=ink, color=ink, width=0.6)
        c.segment((x(e), y + 0.12), (x(e) + dx, y + dy), color=ink, width=0.8)
        lines(c, x(e) + dx, y + dy + 0.6, [n, f"{e}"], ink)
