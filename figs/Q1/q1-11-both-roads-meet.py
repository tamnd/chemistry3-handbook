"""Q1, Chapter 11, fig:pic-both-roads. Two roads from two ends to one function."""

from _q1_11 import FIRST, FULL, H2, INK, MIXED, SECOND, figure, page, row, sheet, text

H = 3.5
r = row("curves", "R_bohr", "1.4")
LAM, MIX, S = float(r["ionic_over_covalent_size"]), float(r["second_over_first_size"]), H2.areas(1.4, float(r["zeta_mixed"]))[0]
T = -MIX * (1 + S) / (1 - S)
assert abs((1 - T) / (1 + T) - LAM) < 1e-4 and (round(LAM, 2), round(MIX, 2)) == (0.26, -0.11)


@figure("q1-11-both-roads-meet", size=(FULL, H), kind="drawing",
        alt="Two rows of small sheets with four corners that lead to one sheet on the right. Upper road: four equal full discs, minus 0.11 of a sheet with two full and two dashed discs. Lower road: two full discs on the corners with one electron at each atom, plus 0.26 of a sheet with discs on the other two corners. Both arrows end at the same sheet, with two large discs and two small ones.")
def roads(c):
    page(c, FULL, H)
    s, xs = 1.85, (0.75, 4.75, 10.6)
    for y, col, name, a, sign, b, what in ((5.35, FIRST, "both in one orbital", (1, 1, 1, 1), rf"$-\;{-MIX:.2f}\;\times$", (1, 1, -1, -1), "both in the difference"),
                                           (1.35, SECOND, "one at each atom", (0, 0, 1, 1), rf"$+\;{LAM:.2f}\;\times$", (1, 1, 0, 0), "both at one atom")):
        sheet(c, xs[0], y, s, a, names=True)
        sheet(c, xs[1], y, s, b, names=False)
        text(c, (xs[0] + s + xs[1]) / 2, y + s / 2, sign, col, size="small", gap=0)
        text(c, xs[0] + s / 2, y + s + 0.4, name, col, size="small", gap=0)
        text(c, xs[1] + s / 2, y + s + 0.4, what, size="small", gap=0)
        up = 1 if y > 3 else -1
        c.path([(xs[1] + s + 0.25, y + s / 2), (xs[1] + s + 1.7, y + s / 2), (xs[2] - 0.75, 4.3 + 0.55 * up)], color=col, width=2.0, arrow="->")
    sheet(c, xs[2], 3.35, s, (LAM, LAM, 1, 1))
    text(c, xs[2] + s / 2, 5.6, "one function", MIXED, size="small", gap=0)
    text(c, xs[2] + s / 2, 2.3, "1.4 bohr, best size", INK, gap=0)
