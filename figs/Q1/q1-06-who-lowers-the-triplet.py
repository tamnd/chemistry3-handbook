"""Q1, Chapter 6, fig:spi-who-lowers-the-triplet. Triplet minus singlet for helium 1s2s, part by part, from our own calculation (50 functions with the distance of the electrons)."""

from _q1_06 import INK, KINETIC, MOST, POTENTIAL, TOTAL, WALL, page, text, tint

from chb.figlib import figure

H = 2.3
PARTS = (("motion", 0.80, KINETIC), ("pull of the nucleus", -2.10, POTENTIAL), ("push", 0.50, POTENTIAL), ("sum", -0.80, TOTAL))
assert abs(sum(v for _, v, _ in PARTS[:3]) - PARTS[3][1]) < 0.011


@figure("q1-06-who-lowers-the-triplet", size=(MOST, H), kind="graph",
        alt="Four bars in electronvolts, triplet minus singlet. Motion plus 0.80, pull of the nucleus minus 2.10, push plus 0.50, and the sum minus 0.80. Only the pull goes to the left.")
def parts(c):
    page(c, MOST, H)
    x0, k = 8.75, 2.05
    for i, (w, v, col) in enumerate(PARTS):
        y = 4.55 - 0.98 * i - (0.15 if i == 3 else 0)
        c.path([(x0, y - 0.29), (x0 + k * v, y - 0.29), (x0 + k * v, y + 0.29), (x0, y + 0.29)], closed=True, color=col, fill=tint(col, 0.5), width=0.9)
        text(c, x0 + k * v, y, f"${v:+.2f}$", INK, "right" if v > 0 else "left", gap=4)
        text(c, 0.2, y, w, col, "right", gap=0, size="small")
    c.segment((0.2, 2.05), (11.9, 2.05), color=WALL, width=0.6)
    c.segment((x0, 0.95), (x0, 5.05), color=INK, width=1.0)
    text(c, x0 - 0.25, 5.35, "triplet lower", INK, "left", gap=4)
    text(c, x0 + 0.25, 5.35, "higher", INK, "right", gap=4)
    text(c, x0, 0.75, "triplet minus singlet, eV", INK, "below", gap=2)
