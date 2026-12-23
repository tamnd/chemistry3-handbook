"""Q1, Chapter 8, fig:hli-why-it-does-not-part. A sum that can be cut, and a sum with a term that holds both places."""

from _q1_08 import INK, KINETIC, NEAR, PLUS, PUSH, SQUARE, page, text, tint

from chb.figlib import figure

H = 2.3


@figure("q1-08-why-it-does-not-part", size=(NEAR, H), kind="drawing",
        alt="Left: two cards, one for the place of electron 1 and one for the place of electron 2, and between them a dashed line where one can cut. Right: the same two cards, and under them a bar with the term one over r12 "
            "that lies across both. The dashed line of the cut is stopped by the bar.")
def part(c):
    page(c, NEAR, H)
    for x0, whole in ((0.25, False), (6.75, True)):
        for i, col in ((1, PLUS), (2, SQUARE)):
            a = x0 + (i - 1) * 3.0
            c.rounded_rect(a, 2.35, a + 2.8, 4.95, 0.18, color=col, fill=tint(col, 0.92), width=1.0)
            text(c, a + 1.4, 4.45, f"only place {i}", col)
            text(c, a + 1.4, 3.25, rf"$-\frac12\nabla_{i}^2 - \frac{{2}}{{r_{i}}}$", INK, size="small")
        m = x0 + 2.9
        if whole:
            c.rounded_rect(x0 + 0.5, 1.05, x0 + 5.3, 2.05, 0.18, color=PUSH, fill=tint(PUSH, 0.8), width=1.4)
            text(c, m, 1.55, r"both places: $\frac{1}{r_{12}}$", INK)
            for s in (-1.5, 1.5):
                c.segment((m + s, 2.05), (m + s, 2.35), color=PUSH, width=2.4)
            c.path([(m, 5.5), (m, 2.12)], color=KINETIC, width=1.6, dash="dashed")
            c.segment((m - 0.22, 2.08), (m + 0.22, 2.08), color=KINETIC, width=2.4)
            text(c, m, 0.5, "no cut", INK)
        else:
            c.path([(m, 5.5), (m, 1.05)], color=KINETIC, width=1.6, dash="dashed")
            text(c, m, 0.5, "cut here", INK)
