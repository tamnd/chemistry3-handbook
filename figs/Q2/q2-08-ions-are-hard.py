"""Q2, Chapter 8, fig:sur-ions-are-hard. A hole that is 5 percent too large, and the gain of a chloride ion."""
from _q2_08 import BAD, FULL, GOOD, HYBRID, MINUS, SEA, STRUT, bar, born, figure, lines, num, page, sea, tint


@figure("q2-08-ions-are-hard", size=(FULL, 2.6), kind="graph",
        alt="Left, a chloride ion in a hole of 181 pm and a dashed hole of 190 pm in a blue body. Right, two long bars, 378.9 and 360.9 kJ/mol, that look almost alike. Below, on a scale that is ten times larger, a red bar of 18.0 for the loss and a green bar of 5.7 for a factor of ten.")
def chart(c):
    page(c, FULL, 2.6)
    sea(c, 0.1, 1.2, 4.5, 6.2)
    p = (2.3, 3.75)
    k = 1.7 / 181
    c.circle(p, 181 * 1.05 * k, color=SEA, fill="white", width=1.1, dash="dashed")
    c.circle(p, 181 * k, color=MINUS, fill=tint(MINUS, 0.7), width=1.1)
    c.text(p, r"$\mathrm{Cl}^-$", pos="center", gap=0, halo=False)
    lines(c, 2.3, 0.7, "181 pm and 190 pm")
    a, b = -born(181), -born(181 * 1.05)
    assert abs(a - b - 18.0) < 0.05
    x0, u = 5.6, 7.3 / 400
    for y, v, w in ((5.55, a, "181 pm"), (4.65, b, "190 pm")):
        bar(c, x0, y - 0.3, x0 + u * v, y + 0.3, HYBRID, k=0.6)
        c.text((x0 + u * v / 2, y), STRUT + f"hole of {w}: {num(v, 1)} kJ/mol", pos="center", gap=0, halo=False)
    lines(c, x0, 3.7, "ten times larger scale:", pos="right", color="muted", size="footnotesize")
    for y, v, col, w in ((3.0, a - b, BAD, "lost: "), (2.05, 5.708, GOOD, "a factor of ten: ")):
        bar(c, x0, y - 0.3, x0 + 10 * u * v, y + 0.3, col, k=0.6)
        c.text((x0 + 10 * u * v + 0.15, y), STRUT + f"{w}{num(v, 1)}", pos="right", gap=0, color=col)
    lines(c, x0, 0.9, "gain in water, kJ/mol", pos="right", size="footnotesize", color="muted")
