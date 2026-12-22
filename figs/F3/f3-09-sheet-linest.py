"""F3, Chapter 9, fig:fit-sheet-linest. The block of ten numbers that LINEST gives for the clock, with their names."""

from _f3_09 import CLOCK, LINE, MEANS, MG, REST, near

from chb.figlib import FULL, figure

F_RATIO = CLOCK.b ** 2 / CLOCK.ub ** 2
LINE_SUM = CLOCK.total - CLOCK.rest
BLOCK = [[f"{CLOCK.b:.3f}", f"{CLOCK.a:.1f}"], [f"{CLOCK.ub:.3f}", f"{CLOCK.ua:.1f}"], [f"{CLOCK.r2:.3f}", f"{CLOCK.u:.1f}"],
         [f"{F_RATIO:.0f}", "3"], [f"{LINE_SUM:.0f}", f"{CLOCK.rest:.0f}"]]
print(BLOCK)
assert BLOCK[0] == ["1.448", "-7.7"] and BLOCK[1] == ["0.079", "8.1"] and BLOCK[2] == ["0.991", "7.9"]
assert near(F_RATIO, LINE_SUM / CLOCK.u ** 2, 6)
W, H = 1.65, 0.52
LEFT = ["slope $B$", "$u_B$", "$r^2$", "", "squares of the line"]
RIGHT = ["constant $A$", "$u_A$", "scatter $u$", "$N - 2$", "squares of the rest"]


@figure("f3-09-sheet-linest", size=(FULL, 2.1), kind="drawing",
        alt="A piece of a spreadsheet. Columns A and B hold the five pairs of milligrams and seconds. Columns D and E hold the "
            "block of five rows from LINEST: 1.448 and -7.7, 0.079 and 8.1, 0.991 and 7.9, then the number "
            f"{F_RATIO:.0f} and 3, then two sums of squares. Names stand beside the block.")
def sheet(c):
    def cell(col, row, s, **kw):
        x, y = col * W, -row * H
        c.polygon([(x, y), (x + W, y), (x + W, y - H), (x, y - H)], color="muted", width=0.5, **kw)
        if s:
            c.text((x + W / 2, y - H / 2), s, pos="center")
    for k, s in enumerate("ABCDE"):
        cell(k, 0, s, fill="light")
    for r in range(5):
        c.text((0, -(r + 1.5) * H), str(r + 1), pos="left", gap=5, color="muted")
        cell(0, r + 1, f"{MG[r]:.3f}")
        cell(1, r + 1, f"{MEANS[r]:.2f}")
        cell(2, r + 1, "")
        for k in (0, 1):
            cell(3 + k, r + 1, BLOCK[r][k].replace("-", "$-$"))
        c.text((5 * W, -(r + 1.5) * H), "   ".join(s for s in (LEFT[r] + ("," if LEFT[r] else ""), RIGHT[r]) if s), pos="right", gap=8,
               color=LINE if r < 2 else REST)
    c.polygon([(3 * W, -H), (5 * W, -H), (5 * W, -6 * H), (3 * W, -6 * H)], color=LINE, width=1.4)
