"""Q1, Chapter 11, fig:pic-curve-of-each. Both pictures with unchanged atoms, and the known curve."""

from _q1_11 import FIRST, FULL, H2, PM, SECOND, TOTAL, ev, figure, frame, known, level_axis, line, np, page, row, text, upright, zero

H = 3.5
A, B = (row("lowest", "function", n) for n in ("orbitals", "atoms"))
assert (round(float(A["depth_eV"]), 2), round(float(B["depth_eV"]), 2), round(-ev(known(1.4011)), 2)) == (2.70, 3.16, 4.75)
CROSSES = next(x for x in np.arange(100, 300, 0.1) if ev(H2.orbitals(x / PM)) > 0)
assert 140 < CROSSES < 160


@figure("q1-11-curve-of-each-picture", size=(FULL, H), kind="graph",
        alt="Energy in electronvolts from two free atoms against the distance from 40 to 300 picometres, with a line for each electronvolt. The known curve has its valley at 74 picometres and minus 4.75. The curve with one electron at each atom is at minus 3.16 near 87 picometres. The curve with one orbital is at minus 2.70 near 85 picometres, crosses the zero line near 146 picometres and rises to 5 on the right. The other two come to zero from below.")
def curves(c):
    page(c, FULL, H)
    f = frame(c, (40, 300), (-5, 6), (1.2, 1.1, 12.8, 8.0))
    upright(c, f, range(-5, 7), name="E")
    level_axis(c, f, range(50, 251, 50), unit="pm", grid=True)
    zero(c, f)
    line(c, f, lambda x: ev(H2.orbitals(x / PM)), 40, 300, FIRST, 1.9, "dashed", 240)
    line(c, f, lambda x: ev(H2.atoms(x / PM)), 40, 300, SECOND, 1.9, n=240)
    line(c, f, lambda x: ev(known(x / PM)), 40, 300, TOTAL, 2.1, n=240)
    text(c, *f(212, 3.35), "both in one orbital", FIRST, "left", gap=5, size="small")
    c.path([f(160, -3.1), f(133, -1.62)], color=SECOND, width=0.6)
    text(c, *f(160, -3.1), "one at each atom", SECOND, "right", gap=3, size="small")
    c.path([f(150, -4.3), f(101, -3.97)], color=TOTAL, width=0.6)
    text(c, *f(150, -4.3), "known", TOTAL, "right", gap=3, size="small")
    text(c, *f(298, 0), "two free atoms", "#4B5563", "above left", gap=3)
