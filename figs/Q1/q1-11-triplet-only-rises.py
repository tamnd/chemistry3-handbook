"""Q1, Chapter 11, fig:pic-triplet. Singlet and triplet of two hydrogen atoms."""

from _q1_11 import FULL, H2, KINETIC, TOTAL, ev, figure, frame, known, level_axis, line, math, page, smooth, text, upright, zero

H = 3.2
ROWS = [(float(r["R_bohr"]), ev(float(r["E_all_equal_spins"]))) for r in H2.table("all-mixings")]
RISE = smooth([r for r, _ in ROWS], [math.log(e) for _, e in ROWS])
assert abs(dict(ROWS)[2.0] - 2.82) < 0.01


@figure("q1-11-triplet-only-rises", size=(FULL, H), kind="graph",
        alt="Energy in electronvolts from two free atoms against the distance out to 6 bohr. The curve of the singlet has a valley of 4.75 at 1.4 bohr. The dashed curve of the triplet has no valley: it falls from 7 at 1.25 bohr to nearly zero at 5 bohr and lies above zero everywhere.")
def hill(c):
    page(c, FULL, H)
    f = frame(c, (0.8, 6), (-5, 7), (1.2, 1.1, 12.8, 7.1))
    upright(c, f, (-4, -2, 0, 2, 4, 6), name="E")
    level_axis(c, f, range(1, 6))
    zero(c, f, "two free atoms")
    line(c, f, lambda x: math.exp(RISE(x)), 1, 6, KINETIC, 2.0, "dashed", 200)
    for p in ROWS:
        if p[1] < 7:
            c.point(f(*p), color=KINETIC, r=2.2)
    line(c, f, lambda x: ev(known(x)), 0.8, 6, TOTAL, 2.0, n=200)
    text(c, *f(2.0, 2.9), "triplet: equal spins", KINETIC, "right", gap=6, size="small")
    text(c, *f(2.55, -3.1), "singlet: paired spins", TOTAL, "right", gap=6, size="small")
