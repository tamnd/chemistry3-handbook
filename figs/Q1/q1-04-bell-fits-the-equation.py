"""Q1, Chapter 4, fig:vib-bell-fits-the-equation. For the bell curve: the energy of motion from the bend, the parabola, and their sum, in units of the step."""

from _q1_04 import FULL, INK, KINETIC, PLUS, POTENTIAL, TOTAL, frame, np, page, psi, text, wave

from chb.figlib import figure

H = 2.7
motion = lambda q: 0.5 - q * q / 2                                 # minus half of the bend, over the function
spring = lambda q: q * q / 2
_q, _d = np.linspace(-3, 3, 13), 1e-3
_bend = (psi(0, _q + _d) - 2 * psi(0, _q) + psi(0, _q - _d)) / _d ** 2 / psi(0, _q)
assert np.allclose(-0.5 * _bend, motion(_q), atol=1e-5) and np.allclose(motion(_q) + spring(_q), 0.5)


@figure("q1-04-bell-fits-the-equation", size=(FULL, H), kind="graph",
        alt="Left, the bell curve, blue, over a scale from minus 3 to 3 in units of b. Right, three curves on the same scale: the energy of motion is a parabola that opens downward from one half, the energy of the "
            "spring opens upward from zero, and their sum is a flat line at one half.")
def fits(c):
    page(c, FULL, H)
    f = frame(c, (-3, 3), (0, 0.82), (0.45, 0.95, 5.6, 5.4))
    f.axes("x/b", r"\psi_0", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(), over=(0.1, 0.25))
    wave(c, [f(q, float(psi(0, q))) for q in np.linspace(-3, 3, 200)], f(0, 0)[1])
    text(c, *f(1.35, 0.55), "bell curve", PLUS, "right", gap=0)
    g = frame(c, (-3, 3), (-2.5, 2.5), (7.3, 0.95, 12.45, 5.4))
    g.axes("x/b", r"E/\hbar\omega", xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(-2, -1, 0, 1, 2), over=(0.1, 0.25))
    c.segment(g(-3, 0), g(3, 0), color=INK, width=0.6)
    g.curve(spring, -2.236, 2.236, color=POTENTIAL, width=1.8)
    g.curve(motion, -2.449, 2.449, color=KINETIC, width=1.8, dash="dashed")
    c.segment(g(-3, 0.5), g(3, 0.5), color=TOTAL, width=2.0)
    text(c, *g(0, 1.95), "spring", POTENTIAL)
    text(c, *g(0, -1.6), "motion", KINETIC)
    text(c, *g(2.95, 0.5), "sum", TOTAL, "above left", gap=2)
