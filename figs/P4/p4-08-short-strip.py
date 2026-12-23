"""P4, Chapter 8, fig:pas-short-strip. A short piece and one three times as long: the same number crosses in a minute."""

from _p4_08 import FORWARD, FULL, INK, LAND, PASS, SMALL, land, math, np, page, text, walker

from chb.figlib import figure

H = 2.4
T = 3.6
PIECES = ((3.3, 1.35, 2, 1), (9.9, 4.05, 6, 3))          # middle, length in cm, how many go right, minutes from stone to stone
assert len({n / m for _, _, n, m in PIECES}) == 1 and math.isclose(PIECES[1][1], 3 * PIECES[0][1])


@figure("p4-08-short-strip", size=(FULL, H), kind="drawing",
        alt="Two passes from the side. On the left a short piece between two stones has two people who go to the right, and each needs one minute. On the right a piece three times as long "
            "has six people, and each needs three minutes. In both, two people cross in a minute.")
def strip(c):
    page(c, FULL, H)
    for m, l, n, t in PIECES:
        a, b, h = m - l / 2, m + l / 2, 3.0 if l < 2 else 3.35
        flat = 2.3
        def ground(x, m=m, flat=flat):
            d = max(abs(x - m) - flat, 0)
            return T - 1.5 * d ** 1.7
        land(c, [(x, ground(x)) for x in np.linspace(m - h, m + h, 90)], 1.55)
        for x in (a, b):
            c.polygon([(x - 0.15, T), (x - 0.09, T + 0.24), (x + 0.07, T + 0.27), (x + 0.16, T)], color=INK, width=0.9, fill="#CBD5E1")
        for i in range(n):
            walker(c, a + (i + 0.5) * l / n, T + 0.03, 0.85, FORWARD)
        c.arrow((a, T - 0.33), (b, T - 0.33), color=PASS, width=0.9, both=True)
        text(c, m, T - 0.72, "1 minute" if t == 1 else f"{t} minutes", PASS, size=SMALL)
        c.arrow((b + 0.25, T + 1.15), (b + 1.0, T + 1.15), color=FORWARD, width=1.4)
        text(c, m, 5.45, f"{n} go to the right", FORWARD)
        c.label((m, 0.75), rf"\frac{{{n}}}{{{t}\ \mathrm{{min}}}} = 2\ \text{{in a minute}}", pos="center", color=INK)
