"""F1, Chapter 3, fig:bal-leftover-atoms. The atoms of burning ammonia in pairs, for a guess and for the numbers that fit.

The web page has a moving version, `interactive/leftover-atoms`, where the reader sets the four numbers.
"""

from _f1_03 import BLUE, RED, excess, table

from chb.figlib import FULL, figure

BURN = ("NH3", "O2", "NO", "H2O")
A = table(BURN, ("N", "H", "O"))
GUESSES = ((2, 2, 2, 3), (4, 5, 4, 6))
assert [excess(A, (-a, -b, c, d)) for a, b, c, d in GUESSES] == [[0, 0, 1], [0, 0, 0]]


@figure("f1-03-leftover-atoms", size=(FULL, 2.35), kind="drawing",
        alt="Two counts of atoms, with a row of dots for those that go in and one for those that come out. For 2 ammonia, 2 oxygen, 2 nitrogen monoxide "
            "and 3 water there are 2 and 2 nitrogen, 6 and 6 hydrogen, 4 and 5 oxygen: one oxygen atom has no partner. For 4, 5, 4 and 6 there are 4 and "
            "4, 12 and 12, 10 and 10.")
def leftover(c):
    for (a, b, n, w), x, name, step in ((GUESSES[0], 0.0, "(a)", 0.62), (GUESSES[1], 9.3, "(b)", 0.62)):
        c.label((x + 0.2, 6.5), rf"\text{{{name}}}\quad {a}\,\mathrm{{NH_3}} + {b}\,\mathrm{{O_2}} \rightarrow {n}\,\mathrm{{NO}} + {w}\,\mathrm{{H_2O}}",
                pos="right", gap=0)
        for i, (e, row) in enumerate(zip("NHO", A, strict=True)):
            y = 5.2 - 2.0 * i
            into, out = row[0] * a + row[1] * b, row[2] * n + row[3] * w
            c.label((x + 0.4, y - 0.35), rf"\mathrm{{{e}}}", pos="center")
            for word, count, yy in (("in", into, y), ("out", out, y - 0.7)):
                c.text((x + 1.95, yy), word, pos="left", gap=0, color="muted")
                c.label((x + 2.65, yy), str(count), pos="center")
                for k in range(count):
                    p = (x + 3.35 + step * k, yy)
                    if k < min(into, out):
                        c.circle(p, 0.19, fill=BLUE, color=BLUE)
                    else:
                        c.circle(p, 0.2, fill="white", color=RED, width=1.9)
                        c.text((p[0] + 0.45, yy), "no partner", pos="right", gap=0, color=RED)
    c.view(-0.2, 20.4, -0.1, 7.0)
