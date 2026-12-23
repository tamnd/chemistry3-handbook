"""P4, Chapter 5, fig:war-one-molecule. An energy of one molecule, a barrier of one step, and a slope of a whole sample."""

from _p4_05 import FULL, GREY, INK, LINE, N2O5, READY, USED, card, dots, frame, math, page, text, tint

from chb.figlib import figure

H = 2.7


@figure("p4-05-one-molecule-has-no-slope", size=(FULL, H), kind="graph",
        alt="Three panels. Energy: one molecule on a ladder of energies, now at 9 kilojoules per mole, before at 1. Barrier: the height of a hill on the path of one step. "
            "Activation energy: the slope of a line through measured points.")
def three(c):
    page(c, FULL, H)
    heads = (("an energy", "one molecule, one moment", USED), ("a barrier", "one step, one path", READY), ("an activation energy", "a sample, a line of points", LINE))
    for k, (a, b, col) in enumerate(heads):
        x = 2.25 + 4.48 * k
        card(c, x - 2.12, 0.1, x + 2.12, 6.7, fill="white")
        text(c, x, 6.25, a, col)
        text(c, x, 5.8, b, "muted", size="footnotesize")
    # one molecule on a scale of energy
    x, y0, k = 1.35, 0.8, 0.36
    c.arrow((x, y0), (x, 5.3), width=0.9)
    for e in (0, 5, 10):
        c.tick((x, y0 + k * e), (-1, 0))
        text(c, x, y0 + k * e, str(e), "ink", "left", gap=6, size="footnotesize")
    text(c, x, 5.05, "kJ/mol", "ink", "right", gap=5, size="footnotesize")
    c.circle((x + 0.8, y0 + k * 1), 0.16, width=0.7, color=USED, fill="white")
    c.circle((x + 0.8, y0 + k * 9), 0.16, width=0.7, color=USED, fill=tint(USED, 0.3))
    c.arrow((x + 0.8, y0 + k * 1 + 0.24), (x + 0.8, y0 + k * 9 - 0.24), color="muted", width=0.7)
    text(c, x + 0.95, y0 + k * 9, "now", USED, "right", gap=4, size="footnotesize")
    text(c, x + 0.95, y0 + k * 1, "before", USED, "right", gap=4, size="footnotesize")
    # a hill
    f = frame(c, (0, 1), (0, 1), (4.95, 0.95, 8.5, 5.2))
    c.arrow(f(0, 0), f(0, 1.02), width=0.8)
    c.arrow(f(0, 0), f(1.02, 0), width=0.8)
    f.curve(lambda u: 0.3 - 0.18 / (1 + math.exp(-14 * (u - 0.55))) + 0.52 * math.exp(-((u - 0.5) / 0.14) ** 2), 0.03, 0.97, color=INK, width=1.3)
    c.segment(f(0.04, 0.3), f(0.62, 0.3), color=GREY, width=0.6, dash="dashed")
    top = 0.3 - 0.18 / (1 + math.exp(-14 * (0.492 - 0.55))) + 0.52
    c.arrow(f(0.492, 0.3), f(0.492, top), color=READY, width=1.2)
    text(c, 6.73, 0.62, "path", "ink", size="footnotesize")
    text(c, 4.95, 5.1, "energy", "ink", "right", gap=5, size="footnotesize")
    # a line of points
    g = frame(c, (2.9, 3.42), (-11.2, -4.4), (9.45, 0.95, 12.9, 5.2))
    c.arrow(g(2.9, -11.2), (9.45, 5.3), width=0.8)
    c.arrow(g(2.9, -11.2), (13.0, 0.95), width=0.8)
    c.segment(g(2.93, N2O5.ln(2.93e-3)), g(3.39, N2O5.ln(3.39e-3)), color=LINE, width=1.3)
    dots(c, g, N2O5.x * 1e3, N2O5.y, INK, 1.9)
    text(c, 9.45, 5.1, r"$\ln k$", "ink", "right", gap=5, size="footnotesize")
    text(c, 11.2, 0.6, r"$1/T$", "ink", size="footnotesize")
    text(c, *g(3.17, N2O5.ln(3.17e-3)), "slope", LINE, "right", gap=8, size="footnotesize")
