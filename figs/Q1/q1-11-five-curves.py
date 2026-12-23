"""Q1, Chapter 11, fig:pic-five-curves. Five functions and the known curve."""

from _q1_11 import FIRST, FULL, H2, MIXED, SECOND, TOTAL, best, ev, figure, frame, known, level_axis, line, page, row, text, upright, zero

H = 3.5
assert abs(float(row("lowest", "function", "mixed, best size")["depth_eV"]) - 4.03) < 0.005


@figure("q1-11-five-curves", size=(FULL, H), kind="graph",
        alt="Energy in electronvolts from two free atoms against the distance out to 7 bohr. Two dashed curves of one orbital, thin and thick, have shallow valleys and climb to more than 5 at the right. Two full curves of one electron at each atom are deeper and come to zero. The mixture lies below them, 4.03 deep. The known curve is the lowest everywhere, 4.75 deep.")
def five(c):
    page(c, FULL, H)
    f = frame(c, (0.8, 7), (-5, 6), (1.2, 1.1, 9.9, 7.9))
    upright(c, f, (-4, -2, 0, 2, 4, 6), name="E")
    level_axis(c, f, range(1, 7))
    zero(c, f)
    for name, g, col, dash in (("orbitals", H2.orbitals, FIRST, "dashed"), ("atoms", H2.atoms, SECOND, "solid")):
        line(c, f, lambda x, g=g: ev(g(x)), 0.8, 7, col, 0.8, dash, 200)
        line(c, f, lambda x, name=name: ev(best(name, x)), 0.8, 7, col, 2.0, dash, 100)
    line(c, f, lambda x: ev(best("mix", x)), 0.8, 7, MIXED, 2.0, "dash dot", 100)
    line(c, f, lambda x: ev(known(x)), 0.8, 7, TOTAL, 2.0, n=200)
    keys = (("one orbital", "unchanged", FIRST, 0.8, "dashed"), ("one orbital", "best size", FIRST, 2.0, "dashed"), ("one at each atom", "unchanged", SECOND, 0.8, "solid"),
            ("one at each atom", "best size", SECOND, 2.0, "solid"), ("mixture", "best size", MIXED, 2.0, "dash dot"), ("known curve", "", TOTAL, 2.0, "solid"))
    for i, (a, b, col, w, dash) in enumerate(keys):
        y = 7.55 - 1.08 * i
        c.segment((10.35, y), (11.0, y), color=col, width=w, dash=dash)
        text(c, 11.05, y, a, col, "right", gap=1)
        if b:
            text(c, 11.05, y - 0.38, b, pos="right", gap=1)
