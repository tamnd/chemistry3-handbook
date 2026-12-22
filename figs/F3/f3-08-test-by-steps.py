"""F3, Chapter 8, fig:two-test-by-steps. The t-test of the globe as a flow of numbers."""

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, GAP, GLOBE_GAP, GLOBE_T, GLOBE_U, MADE, freedom, of_mean, p_of_t, tint

from chb.figlib import WIDE, figure

U1, U2, NU = 1000 * of_mean(COMPOUNDS), 1000 * of_mean(FROM_AIR), freedom(COMPOUNDS, FROM_AIR)
assert [f"{U1:.3f}", f"{U2:.3f}", f"{1000 * GLOBE_U:.3f}", f"{1000 * GLOBE_GAP:.2f}", f"{GLOBE_T:.1f}", f"{NU:.1f}"] == ["0.488", "0.054", "0.491", "10.64", "21.7", "7.2"]
assert p_of_t(GLOBE_T, NU) < 0.001


@figure("f3-08-test-by-steps", size=(WIDE, 2.7), kind="drawing",
        alt="Boxes joined by arrows. Top: the compounds with N 8 and s 1.38 milligrams, and the air with N 7 and s 0.14 milligrams. "
            "Below: the two uncertainties 0.488 and 0.054, and the gap 10.64 milligrams. Then the uncertainty of the gap 0.491, "
            "the ratio 21.7 and the degrees of freedom 7.2. At the bottom P, below 0.001.")
def test_by_steps(c):
    def box(x, y, w, words, colour, second=None):
        h = 0.95 if second else 0.62
        c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True,
               fill=tint(colour, 0.85), color=colour, width=0.7)
        if second:
            c.text((x, y + 0.2), words, pos="center", color=colour, size="footnotesize")
            c.text((x, y - 0.2), second, pos="center", size="footnotesize")
        else:
            c.text((x, y), words, pos="center", size="footnotesize")
        return x, y, w, h

    def join(p, q):
        c.arrow((p[0], p[1] - p[3] / 2), (q[0], q[1] + q[3] / 2), color="muted", width=0.7)

    one = box(1.6, 6.0, 3.3, "compounds, $N = 8$", MADE, "2299.47 mg, $s = 1.38$ mg")
    two = box(8.6, 6.0, 3.3, "air, $N = 7$", AIR, "2310.11 mg, $s = 0.14$ mg")
    u1 = box(1.1, 4.4, 2.3, "$u_1 = 0.488$ mg", MADE)
    gap = box(5.1, 4.4, 2.6, "gap $= 10.64$ mg", GAP)
    u2 = box(9.1, 4.4, 2.3, "$u_2 = 0.054$ mg", AIR)
    u = box(3.1, 2.9, 2.2, "$u = 0.491$ mg", GAP)
    nu = box(8.1, 2.9, 1.8, r"$\nu = 7.2$", GAP)
    t = box(4.4, 1.5, 1.8, "$t = 21.7$", GAP)
    p = box(6.2, 0.1, 2.4, "$P$ below 0.001", GAP)
    for a, b in ((one, u1), (one, gap), (two, gap), (two, u2), (u1, u), (u2, u), (u1, nu), (u2, nu), (gap, t), (u, t), (t, p), (nu, p)):
        join(a, b)
