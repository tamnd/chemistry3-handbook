"""Q1, Chapter 5, fig:hat-check-extra-wall. Three curves of the potential energy on the line, without their numbers, for the first question."""

from _q1_05 import HBAR2, INK, KINETIC, PLUS, POTENTIAL, PULL, WIDE, frame, np, page, text

from chb.figlib import figure

H = 2.5
CURVES = (("A", 1, 0, POTENTIAL, "solid", 200, "above"), ("B", 1, 1, KINETIC, "dashed", 60, "right"), ("C", 2, 0, PLUS, "dotted", 230, "below"))


@figure("q1-05-check-extra-wall", size=(WIDE, H), kind="graph",
        alt="Three curves of energy against the distance from 0 to 400 picometres. A and C fall toward the nucleus, and C lies twice as deep as A at each distance. B comes from the right close to A, turns up, and rises steeply near the nucleus.")
def curves(c):
    page(c, WIDE, H)
    f = frame(c, (0, 400), (-32, 12), (1.0, 0.85, 9.4, 5.4))
    f.axes("r", r"V_\ell", "pm", "eV", xticks=(0, 100, 200, 300, 400), yticks=(-30, -20, -10, 0, 10), over=(0.25, 0.3))
    c.segment(f(0, 0), f(400, 0), color=INK, width=0.6)
    for name, z, l, col, dash, at, pos in CURVES:
        v = lambda r, z=z, l=l: -1000 * PULL * z / r + 1e6 * HBAR2 * l * (l + 1) / r ** 2
        c.path([f(r, v(r)) for r in np.arange(20, 401, 1) if -32 < v(r) < 12], color=col, width=1.8, dash=dash)
    text(c, *f(60, -24), "A", POTENTIAL, "left", gap=6, size="normalsize")
    text(c, *f(44, 8), "B", KINETIC, "right", gap=6, size="normalsize")
    text(c, *f(130, -22.2), "C", PLUS, "right", gap=6, size="normalsize")
