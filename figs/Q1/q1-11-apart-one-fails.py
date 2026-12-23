"""Q1, Chapter 11, fig:pic-apart-one-fails. Both pictures with their best size out to 10 bohr, and the known curve."""

from _q1_11 import FIRST, FULL, SECOND, TOTAL, best, ev, figure, frame, known, level_axis, line, page, row, text, upright, zero

H = 3.2
END = ev(float(row("curves", "R_bohr", "10")["E_orbitals_size"]))
assert abs(END - 6.42) < 0.01 and abs(ev(float(row("curves", "R_bohr", "20")["E_orbitals_size"])) - 7.16) < 0.01


@figure("q1-11-apart-one-fails", size=(FULL, H), kind="graph",
        alt="Energy in electronvolts from two free atoms against the distance out to 10 bohr. All three curves have a valley near 1.4 bohr. The curve with one electron at each atom and the known curve come to zero near 5 bohr and stay there. The curve with one orbital crosses zero near 3 bohr and climbs to 6.4 at 10 bohr, where an arrow marks how much is too high.")
def far(c):
    page(c, FULL, H)
    f = frame(c, (0.8, 10.4), (-5, 7.5), (1.2, 1.1, 12.8, 7.1))
    upright(c, f, (-4, -2, 0, 2, 4, 6), name="E")
    level_axis(c, f, range(1, 10))
    zero(c, f)
    line(c, f, lambda x: ev(best("orbitals", x)), 0.8, 10, FIRST, 2.1, "dashed", 110)
    line(c, f, lambda x: ev(best("atoms", x)), 0.8, 10, SECOND, 2.1, n=110)
    line(c, f, lambda x: ev(known(x)), 0.8, 10, TOTAL, 1.4, n=220)
    text(c, *f(5.2, 4.6), "both in one orbital", FIRST, "left", gap=4, size="small")
    c.path([f(3.9, -2.0), f(2.55, -1.8)], color=SECOND, width=0.6)
    text(c, *f(3.9, -2.0), "one at each atom", SECOND, "right", gap=3, size="small")
    c.path([f(3.0, -3.7), f(1.92, -3.75)], color=TOTAL, width=0.6)
    text(c, *f(3.0, -3.7), "known", TOTAL, "right", gap=3, size="small")
    c.arrow(f(10, 0.1), f(10, END - 0.15), color="#BE123C", width=1.1, both=True)
    text(c, *f(9.95, 3.2), "6.4 eV too high", "#BE123C", "left", gap=4, size="small")
    text(c, *f(8.2, 0), "two free atoms", "#4B5563", "below", gap=4)
