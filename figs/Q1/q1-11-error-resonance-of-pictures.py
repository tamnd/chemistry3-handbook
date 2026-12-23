"""Q1, Chapter 11, fig:pic-error-resonance. The idea of a molecule that swings, crossed out, beside one state with both terms."""

from _q1_11 import INK, KINETIC, MIXED, NARROW, bow, cross, figure, page, sheet, text

H = 2.6


@figure("q1-11-error-resonance-of-pictures", size=(NARROW, H), kind="drawing",
        alt="Left, crossed out in red: a drawing H line H with the word now, a drawing of two ions with the word later, and arrows from one to the other and back. Right: one sheet with four fields that has large discs on the two covalent corners and small discs on the two ionic ones at the same time.")
def swing(c):
    page(c, NARROW, H)
    for y, a, t in ((4.9, r"$\mathrm{H}-\mathrm{H}$", "now"), (2.8, r"$\mathrm{H}^-\ \ \mathrm{H}^+$", "later")):
        c.rounded_rect(1.7, y - 0.45, 4.2, y + 0.45, 0.12, color=INK, width=0.8)
        text(c, 2.95, y, a, size="large", gap=0)
        text(c, 1.5, y, t, pos="left", gap=0, size="small")
    bow(c, (4.35, 4.8), (4.35, 2.9), 0.45)
    bow(c, (4.35 + 0.35, 2.9), (4.35 + 0.35, 4.8), -0.75)
    cross(c, 0.7, 2.0, 5.7, 5.7)
    text(c, 2.95, 0.95, "a molecule that swings", KINETIC, size="small", gap=0)
    s = 2.9
    sheet(c, 8.0, 2.45, s, (0.2645, 0.2645, 1, 1))
    text(c, 8.0 + s + 0.25, 2.45 + 0.75 * s, "ionic:", MIXED, "right", gap=0)
    text(c, 8.0 + s + 0.25, 2.45 + 0.75 * s - 0.4, "small", MIXED, "right", gap=0)
    text(c, 8.0 + s + 0.25, 2.45 + 0.25 * s, "covalent:", MIXED, "right", gap=0)
    text(c, 8.0 + s + 0.25, 2.45 + 0.25 * s - 0.4, "large", MIXED, "right", gap=0)
    text(c, 8.0 + s / 2, 0.95, "one state with both terms in it", size="small", gap=0)
