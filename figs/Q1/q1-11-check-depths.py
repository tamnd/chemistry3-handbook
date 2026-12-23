"""Q1, Chapter 11, fig:pic-check-depths. Four curves of the hydrogen molecule without names."""

from _q1_11 import H2, INK, NARROW, best, ev, figure, frame, known, level_axis, line, page, text, upright, zero

H = 3.1


@figure("q1-11-check-depths", size=(NARROW, H), kind="graph",
        alt="Four curves of energy against distance with the letters a, b, c and d and no names. d has the deepest valley, near 4.7 electronvolts, then a near 4.0, then b near 3.2, then c near 2.7. On the right a, b and d come to zero, and c rises above zero.")
def four(c):
    page(c, NARROW, H)
    f = frame(c, (0.9, 5), (-5, 4), (1.2, 1.1, 12.0, 6.9))
    upright(c, f, range(-5, 5), name="E")
    level_axis(c, f, range(1, 5))
    zero(c, f)
    a, b, o, d = (lambda x: ev(best("mix", x))), (lambda x: ev(H2.atoms(x))), (lambda x: ev(H2.orbitals(x))), (lambda x: ev(known(x)))
    for g, dash, n in ((a, "dash dot", 90), (b, "solid", 200), (o, "dashed", 200), (d, "solid", 200)):
        line(c, f, g, 0.9, 5, INK, 2.2 if g is d else 1.3, dash, n)
    for name, x, y, g, p in (("a", 2.35, -3.7, a, 1.78), ("b", 3.0, -2.6, b, 2.15), ("c", 2.6, 1.6, o, 3.1), ("d", 2.15, -4.7, d, 1.52)):
        c.path([f(x, y), f(p, g(p))], color="#6B7280", width=0.6)
        text(c, *f(x, y), f"({name})", pos="left" if name == "c" else "right", gap=3, size="small")
