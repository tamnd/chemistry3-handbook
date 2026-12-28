"""Q2, Chapter 13, fig:aga-old-and-new. The eight sets of potentials of CASTEP and their gap against one reference program."""
from _q2_13 import BAD, FULL, GOOD, INK, STRUT, figure, frame, lines, num, page, rows

NAMES = {1: "ONCVPSP, May 2015", 2: "ONCVPSP, January 2015", 3: "GBRV 1.4", 4: "OTFG, CASTEP 9.0", 5: "OTFG, CASTEP 8.0", 6: "OTFG, CASTEP 7.0", 7: "OTFG, Materials Studio", 8: "ultrasoft, Vanderbilt"}
SETS = {int(r["place_in_file"]): float(r["mean_meV"]) for r in rows("entries.csv") if r["program"] == "CASTEP"}


@figure("q2-13-old-and-new", size=(FULL, 2.9), kind="graph",
        alt="Eight lines, each with the name of a set of potentials for the program CASTEP and a point at its gap against the reference program. The gaps are 6.5 for the oldest set, 3.4, 2.5, 0.5 and 0.5 for one family from old to new, and 1.1 to 1.5 for three other sets.")
def chart(c):
    page(c, FULL, 2.9)
    assert len(SETS) == 8
    f = frame(c, (0, 7.5), (0, 8), (4.6, 1.1, 12.9, 7.1))
    f.axes("", "", xticks=range(8), yticks=(), over=0)
    for k, i in enumerate((8, 7, 6, 5, 4, 3, 2, 1)):
        y, v = 7.4 - k * 0.93, SETS[i]
        col = BAD if i == 8 else GOOD if i in (4, 5, 6, 7) else INK
        c.segment(f(0, y), f(7.5, y), color="light", width=0.6)
        c.segment(f(0, y), f(v, y), color=col, width=1.2)
        c.point(f(v, y), color=col, hollow=True, r=2.6)
        c.text((4.4, f(0, y)[1]), STRUT + NAMES[i], pos="left", gap=0, color=col, size="footnotesize")
        c.text((f(v, y)[0] + 0.2, f(0, y)[1]), STRUT + num(v, 1), pos="right", gap=0, color=col, size="footnotesize")
    lines(c, 8.75, 0.25, "gap against the reference program, meV for each atom", size="footnotesize")
    lines(c, 10.9, 4.7, "green: one family,", "from old to new", color=GOOD, size="footnotesize")
