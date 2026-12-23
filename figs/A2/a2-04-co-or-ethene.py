"""A2, Chapter 4, fig:frg-co-or-ethene. Two losses of 28 and two ions at 43 under the lens."""

from _a2_04 import FULL, GREY, LOST, MASS, Sheet, exact, figure, page, record, tex, words


def near(name, low, high):
    return next(m for m, h in record(name, 5) if low < m < high)


@figure("a2-04-co-or-ethene", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two enlarged pieces of a mass axis, each 0.07 wide. Left, two losses with the whole number 28, computed: carbon monoxide at 27.9949 "
            "and ethene at 28.0313, 0.0364 apart. Right, two ions with the whole number 43, measured: CH3CO plus of ethanal at 43.0185 "
            "and C3H7 plus of hexane at 43.0550, 0.0365 apart.")
def lens(c):
    page(c, FULL, 2.8)
    a, b = round(near("ACETALDEHYDE", 42.9, 43.1), 4), round(near("N_HEXANE", 42.9, 43.1), 4)
    for x0, left, ticks, axis, two, ink, title in (
            (0.35, 27.98, (28.00, 28.02, 28.04), "mass of what left, in u", ((exact("CO"), "CO", ""), (exact("C2H4"), "C2H4", "")), LOST, "two losses of 28"),
            (7.2, 43.00, (43.02, 43.04, 43.06), "$m/z$ of the ion", ((a, "CH3CO", "+"), (b, "C3H7", "+")), MASS, "two ions at 43")):
        s = Sheet(c, (x0, x0 + 5.9, 1.2, 5.0), left, left + 0.07, "", (), axis, ink)
        for t in ticks:
            c.tick((s.x(t), 1.2), (0, 1), length=5)
            c.label((s.x(t), 1.2), f"{t:.2f}", pos="below", size="footnotesize", gap=3.4, tick=True)
        for (m, name, q), h in zip(two, (0.72, 0.72), strict=True):
            s.bar(m, h, width=3.4)
            words(c, s.x(m), s.y(h) + 0.72, tex(name, q))
            words(c, s.x(m), s.y(h) + 0.28, f"{m:.4f}", colour=ink)
        y = 2.4
        c.arrow((s.x(two[0][0]) + 0.08, y), (s.x(two[1][0]) - 0.08, y), color=GREY, width=0.9, both=True)
        words(c, (s.x(two[0][0]) + s.x(two[1][0])) / 2, y + 0.28, f"{two[1][0] - two[0][0]:.4f}")
        words(c, x0 + 2.95, 6.6, title)
        c.rounded_rect(x0 - 0.25, 0.02, x0 + 6.1, 7.0, 0.15, color=GREY, width=0.7)
    words(c, 7.2 + 1.55, 5.45, "in ethanal")
    words(c, 7.2 + 4.65, 5.45, "in hexane")
