"""Q2, Chapter 8, fig:sur-gas-litre-or-bar. Methane from two gases into water, with the steps to scale."""
from _q2_08 import BAD, FORCE, FULL, HYBRID, INK, SEA, card, figure, frame, lines, np, num, page, tint


@figure("q2-08-gas-litre-or-bar", size=(FULL, 3.2), kind="energy-profile",
        alt="Three levels of the Gibbs energy of methane. Lowest, gas at 1 bar with 0.040 mol/L, drawn as a box with one dot. Above it by 7.96 kJ/mol, gas at 1 mol/L, a box with 25 dots. Above that by 8.37, methane in water at 1 mol/L, a blue box with 25 dots. A long arrow from the lowest to the highest level is marked 16.33.")
def chart(c):
    page(c, FULL, 3.2)
    y = lambda g: 1.35 + 0.31 * g  # noqa: E731
    low, mid, top = 0.0, 7.96, 7.96 + 8.37
    rng = np.random.default_rng(4)
    for g, x, words, n, blue in ((low, 1.6, ("gas, 1 bar", "0.040 mol/L"), 1, False), (mid, 5.1, ("gas", "1 mol/L"), 25, False), (top, 9.9, ("in water", "1 mol/L"), 25, True)):
        c.segment((x - 1.35, y(g)), (x + 1.35, y(g)), color=INK, width=2.0)
        x0, y0 = x - 0.55, y(g) + 0.15
        card(c, x0, y0, x0 + 1.1, y0 + 1.1, fill=tint(SEA, 0.75) if blue else "white")
        pts = [(0.5, 0.55)] if n == 1 else [((i + 0.5) / 5 + 0.05 * rng.uniform(-1, 1), (j + 0.5) / 5 + 0.05 * rng.uniform(-1, 1)) for i in range(5) for j in range(5)]
        for a, b in pts:
            c.point((x0 + 0.05 + a, y0 + 0.05 + b), color=INK, r=1.0)
        lines(c, x, y(g) - 0.3, *words, step=0.42)
    c.segment((3.0, y(low)), (12.5, y(low)), color="muted", width=0.6, dash="dashed")
    c.segment((6.5, y(mid)), (9.0, y(mid)), color="muted", width=0.6, dash="dashed")
    c.arrow((3.55, y(low)), (3.55, y(mid)), color=FORCE, width=1.6)
    lines(c, 3.4, y(3.9), "+7.96", pos="left", color=FORCE)
    c.arrow((7.6, y(mid)), (7.6, y(top)), color=HYBRID, width=1.6)
    c.segment((7.4, y(top)), (8.5, y(top)), color="muted", width=0.6, dash="dashed")
    lines(c, 7.45, y(12.2), "+8.37", pos="left", color=HYBRID)
    c.arrow((12.0, y(low)), (12.0, y(top)), color=INK, width=1.6)
    c.segment((11.3, y(top)), (12.4, y(top)), color="muted", width=0.6, dash="dashed")
    lines(c, 11.85, y(6.5), "+16.33", pos="left")
    lines(c, 0.2, 7.75, "Gibbs energy of methane, kJ/mol", pos="right", size="footnotesize", color="muted")
