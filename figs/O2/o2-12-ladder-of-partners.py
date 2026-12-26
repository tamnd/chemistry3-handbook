"""O2, Chapter 12, fig:amn-ladder. Twelve bases on one line, by the number of their partners."""

from _o2_12 import BUSY, PARTNER, RING, SINGLE, lines, page, words

from chb.figlib import FULL, figure

H = 3.35
LEFT = (("imidazole", RING, 6.95), ("pyridine", RING, 5.23), ("aniline", BUSY, 4.2), ("4-chloroaniline", BUSY, 3.2), ("4-nitroaniline", BUSY, 1.02), ("ethanamide", BUSY, -0.63))
SIX = (("dibutylamine", SINGLE, 11.6), ("butan-1-amine", SINGLE, 10.75), ("tributylamine", SINGLE, 9.9), ("trimethylamine", SINGLE, 9.05), ("ammonia", SINGLE, 8.2), ("morpholine", SINGLE, 7.35))


@figure("o2-12-ladder-of-partners", size=(FULL, H), aspect="auto", kind="graph",
        alt="A vertical axis from minus 1.5 to 12 with twelve marks. On its right are the amines with single bonds: dibutylamine 11.25, butan-1-amine 10.66, tributylamine 9.93, trimethylamine 9.80, "
            "ammonia 9.25 and morpholine 8.49. On its left are imidazole 6.95 and pyridine 5.23, and then those with a busy pair: aniline 4.60, 4-chloroaniline 3.98, 4-nitroaniline 1.02 and ethanamide minus 0.63.")
def ladder(c):
    page(c, FULL, H)
    x = 6.73

    def at(p):
        return 0.9 + 0.545 * (p + 1.2)

    c.path([(x, 0.25), (x, 8.35)], color="ink", width=1.2, arrow="->")
    for p in range(0, 13, 2):
        c.path([(x - 0.08, at(p)), (x + 0.08, at(p))], color="ink", width=0.9)
    for side, row in ((1, SIX), (-1, LEFT)):
        for name, ink, h in row:
            p = PARTNER[name]
            c.circle((x, at(p)), 0.1, n=30, color=None, fill=ink)
            c.path([(x + 0.12 * side, at(p)), (x + 0.5 * side, at(p)), (x + 1.0 * side, at(h)), (x + 1.2 * side, at(h))], color=ink, width=0.9)
            words(c, x + 1.3 * side, at(h), f"{p:.2f}".replace("-", "$-$"), ink, pos="right" if side > 0 else "left")
            words(c, x + 2.25 * side, at(h), name, ink, pos="right" if side > 0 else "left")
    lines(c, 11.2, 2.9, ("a chain more or less:", "one unit or two"), SINGLE)
    lines(c, 2.1, 6.9, ("the pair lies in the", "plane of a ring"), RING)
    c.path([(2.3, 6.35), (2.9, at(6.2))], color=RING, width=0.8, arrow="->")
    lines(c, 11.2, 1.35, ("the pair is busy", "in a ring or a C=O"), BUSY)
    c.path([(9.55, 1.35), (7.15, 1.35)], color=BUSY, width=0.8, arrow="->")
    words(c, x - 0.25, 8.2, "holds the proton well", "muted", pos="left")
    words(c, x - 0.25, 0.35, "lets it go", "muted", pos="left")
