"""Q2, Chapter 1, fig:pln-slide. One gap with three widths of its band, and the share of the upper form at both ends."""
from _q2_01 import BAD, FULL, GOOD, HYBRID, INK, STRUT, bar, figure, lines, page, share


@figure("q2-01-slide-the-error", size=(FULL, 2.7), kind="graph",
        alt="Three number lines from minus 10 to 16 kilojoules per mole with the same gap of 3 and a band that grows: plus or minus 1, 3 and 8. The first band lies on one side of zero, the second touches zero, the third has zero inside. "
            "On the right stands the range of the share of the upper form: 17 to 31 percent, 8 to 50 percent, 1 to 88 percent.")
def slide(c):
    page(c, FULL, 2.7)
    def X(v):
        return 1.75 + (v + 10) * 7.6 / 26
    gap = 3.0
    lines(c, 0.15, 6.45, "error", pos="right", gap=0, color="muted")
    lines(c, 11.6, 6.45, "share of the upper form", color="muted")
    for i, (e, colour, words) in enumerate(((1, GOOD, (17, 31)), (3, HYBRID, (8, 50)), (8, BAD, (1, 88)))):
        y = 5.35 - 1.55 * i
        c.segment((X(-10), y), (X(16), y), color="ink", width=1.0)
        bar(c, X(gap - e), y - 0.3, X(gap + e), y + 0.3, colour, k=0.65)
        c.segment((X(gap), y - 0.4), (X(gap), y + 0.4), color=colour, width=2.2)
        c.text((0.15, y), STRUT + f"± {e}", pos="right", gap=0, color=colour)
        low, high = (round(100 * share(gap + s * e)) for s in (1, -1))
        assert (low, high) == words, (low, high)
        c.text((11.6, y), STRUT + rf"{low} to {high}\,\%", color=colour)
    c.segment((X(0), 1.65), (X(0), 6.0), color=INK, width=1.0, dash="dashed")
    for v in range(-10, 16, 5):
        c.text((X(v), 1.35), STRUT + str(v).replace("-", "−"))
    c.text((X(3), 0.75), STRUT + "gap 3 kJ/mol, one shape of each kind, 25 °C", color="muted")
