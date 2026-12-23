"""Q1, Chapter 11, fig:pic-hand. Two hydrogen molecules push each other."""

from _q1_11 import FULL, GREY, H2, INK, KINETIC, SECOND, SQUARE, ball, ev, figure, page, proton, row, text

H = 2.7
r = row("curves", "R_bohr", "2")
LOW, HIGH = ev(float(r["E_atoms"])), ev(float(r["E_equal_spins"]))
assert (round(LOW, 2), round(HIGH, 2), round(LOW / 4 + 3 * HIGH / 4, 1)) == (-2.82, 4.19, 2.4)


@figure("q1-11-hand-of-hydrogen", size=(FULL, H), kind="drawing",
        alt="Left, two hydrogen molecules, each with two atoms whose electrons have an up and a down arrow and are joined by a full line. Between the inner atoms is a dashed line with a question mark, and red arrows push the molecules apart. Right, three bars: one quarter singlet, minus 0.7, three quarters triplet, plus 3.1, and the sum, plus 2.4 electronvolts.")
def hands(c):
    page(c, FULL, H)
    y = 3.9
    for x0 in (1.35, 5.15):
        c.segment((x0 - 0.5, y), (x0 + 0.5, y), color=SECOND, width=5)
        for t in (-1, 1):
            px = x0 + 0.62 * t
            ball(c, px, y, 0.58)
            proton(c, px, y - 0.18, 0.11)
            c.arrow((px + 0.02, y + (-0.02 if t < 0 else 0.44)), (px + 0.02, y + (0.44 if t < 0 else -0.02)), color=SQUARE, width=1.4)
        text(c, x0, y - 0.95, "a pair", SECOND, size="small", gap=0)
    c.segment((2.62, y), (3.9, y), color=GREY, width=1.0, dash="dashed")
    text(c, 3.25, y + 0.35, "strangers", "#4B5563", gap=0)
    c.arrow((1.6, y + 1.15), (0.5, y + 1.15), color=KINETIC, width=1.6)
    c.arrow((4.9, y + 1.15), (6.0, y + 1.15), color=KINETIC, width=1.6)
    text(c, 3.25, y + 1.15, "they push", KINETIC, size="small", gap=0)
    text(c, 3.25, 1.75, r"two $\mathrm{H}_2$, and no $\mathrm{H}_4$", size="small", gap=0)
    k, x0 = 0.85, 9.35
    c.segment((x0, 1.35), (x0, 5.5), color=INK, width=0.7)
    for yy, v, name, col in ((4.8, LOW / 4, "one quarter singlet", SECOND), (3.45, 3 * HIGH / 4, "three quarters triplet", KINETIC), (2.1, LOW / 4 + 3 * HIGH / 4, "together", INK)):
        c.path([(x0, yy - 0.25), (x0 + k * v, yy - 0.25), (x0 + k * v, yy + 0.25), (x0, yy + 0.25)], closed=True, color=col, width=0.8, fill="#E5E7EB")
        text(c, x0 + 0.1, yy + 0.5, name, col, "right", gap=0)
        text(c, x0 + k * v, yy, f"${v:+.1f}$ eV", col, "right" if v > 0 else "left", gap=4)
    text(c, x0 + 0.9, 0.95, "two strangers at 2 bohr", gap=0)
