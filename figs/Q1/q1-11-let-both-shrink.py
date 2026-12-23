"""Q1, Chapter 11, fig:pic-let-both-shrink. The two pictures with unchanged atoms and with the best size at each distance."""

from _q1_11 import FIRST, FULL, H2, PM, SECOND, TOTAL, best, ev, figure, frame, known, level_axis, line, page, row, text, upright, zero

H = 3.3
A, B = (row("lowest", "function", n) for n in ("orbitals, best size", "atoms, best size"))
assert (round(float(A["depth_eV"]), 2), round(float(B["depth_eV"]), 2)) == (3.49, 3.78)


@figure("q1-11-let-both-shrink", size=(FULL, H), kind="graph",
        alt="Energy in electronvolts from two free atoms against the distance from 50 to 150 picometres. The thin curves of unchanged atoms have valleys of 2.70 and 3.16 near 86 picometres. The thick curves with the best size are deeper, 3.49 and 3.78, and their valleys lie near 74 picometres, over the valley of the known curve at 4.75.")
def shrink(c):
    page(c, FULL, H)
    f = frame(c, (50, 150), (-5, 0.5), (1.2, 1.1, 10.2, 7.4))
    upright(c, f, range(-5, 1), name="E")
    level_axis(c, f, range(60, 121, 20), unit="pm")
    zero(c, f)
    c.segment(f(74.14, -5), f(74.14, 0.5), color="#6B7280", width=0.7, dash="dotted")
    for name, g, col, dash in (("orbitals", H2.orbitals, FIRST, "dashed"), ("atoms", H2.atoms, SECOND, "solid")):
        line(c, f, lambda x, g=g: ev(g(x / PM)), 50, 150, col, 0.8, dash, 160)
        line(c, f, lambda x, name=name: ev(best(name, x / PM)), 50, 150, col, 2.3, dash, 80)
    line(c, f, lambda x: ev(known(x / PM)), 50, 150, TOTAL, 1.3, n=160)
    text(c, *f(150, ev(best("orbitals", 150 / PM))), "one orbital", FIRST, "right", gap=5, size="small")
    x = f(150, 0)[0]
    text(c, x, f(150, ev(H2.atoms(150 / PM)))[1] + 0.12, "one at each atom", SECOND, "right", gap=5, size="small")
    text(c, x, f(150, ev(known(150 / PM)))[1] - 0.12, "known", TOTAL, "right", gap=5, size="small")
    text(c, x, 2.6, "thin: unchanged", pos="right", gap=5)
    text(c, x, 2.15, "thick: best size", pos="right", gap=5)
