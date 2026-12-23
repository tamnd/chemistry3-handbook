"""Q1, Chapter 11, fig:pic-summary. The chapter in four pictures."""

from _q1_11 import FIRST, FULL, INK, MIXED, SECOND, TOTAL, best, ev, figure, frame, known, level_axis, line, page, sheet, text, zero

H = 3.5


@figure("q1-11-summary-two-pictures", size=(FULL, H), kind="graph",
        alt="Four pictures. One: a sheet with four equal discs, one orbital for both electrons. Two: a sheet with two discs, one electron at each atom. Three: a sheet with two large and two small discs, one mixing between the two. Four: three curves of energy against distance, of which only the one with one orbital rises above zero on the right, over the known curve.")
def summary(c):
    page(c, FULL, H)
    s = 2.3
    for x, i, name, col, w, a, b in ((0.7, 1, "one orbital", FIRST, (1, 1, 1, 1), "good near,", "wrong far away"), (3.95, 2, "one at each atom", SECOND, (0, 0, 1, 1), "right far away,", "too strict near"),
                                     (2.3, 3, "one mixing", MIXED, (0.2645, 0.2645, 1, 1), "", "")):
        y = 5.55 if i < 3 else 0.75
        sheet(c, x, y, s, w)
        text(c, x + s / 2, y + s + 0.42, f"{i}  {name}", col, size="small", gap=0)
        for j, t in enumerate((a, b)):
            if t:
                text(c, x + s / 2, y - 0.72 - 0.38 * j, t, gap=0)
    c.arrow((1.0, 4.15), (2.15, 2.7), color=FIRST, width=1.6)
    c.arrow((5.95, 4.15), (4.8, 2.7), color=SECOND, width=1.6)
    text(c, 5.0, 1.75, "both roads", INK, "right", gap=0)
    text(c, 5.0, 1.35, "end here", INK, "right", gap=0)
    f = frame(c, (0.8, 7), (-5, 6), (8.0, 1.1, 13.1, 7.6))
    text(c, 10.5, 8.27, "4  the known curve judges", TOTAL, size="small", gap=0)
    c.path([f(0.8, -5), f(0.8, 6)], color=INK, width=0.5, arrow="->")
    text(c, *f(0.8, 5.8), "energy", pos="right", gap=4)
    level_axis(c, f, (2, 4), unit="bohr")
    zero(c, f)
    line(c, f, lambda x: ev(best("orbitals", x)), 0.8, 7, FIRST, 1.8, "dashed", 90)
    line(c, f, lambda x: ev(best("atoms", x)), 0.8, 7, SECOND, 1.8, n=90)
    line(c, f, lambda x: ev(best("mix", x)), 0.8, 7, MIXED, 1.6, "dash dot", 90)
    line(c, f, lambda x: ev(known(x)), 0.8, 7, TOTAL, 1.8, n=160)
    text(c, *f(4.6, 0), "two free atoms", "#4B5563", "below right", gap=3)
