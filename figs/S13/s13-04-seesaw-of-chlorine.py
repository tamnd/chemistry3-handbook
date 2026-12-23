"""S13, Chapter 4, fig:iso-seesaw-of-chlorine. One hundred atoms of chlorine on a light bar. The bar is level on a foot at the mean."""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, MEAN

from chb.figlib import FULL, figure, tint

M1, M2 = (m for _, m, _ in ISO["Cl"])
N2 = 24
FOOT = M1 + N2 / 100 * (M2 - M1)
assert (f"{FOOT:.2f}", f"{FOOT - M1:.2f}", f"{M2 - FOOT:.2f}") == ("35.45", "0.48", "1.52")
assert abs((100 - N2) * (FOOT - M1) - N2 * (M2 - FOOT)) < 1e-9
S, COLS = 0.27, 8


@figure("s13-04-seesaw-of-chlorine", size=(FULL, 2.75), kind="drawing",
        alt="A bar with a scale from 34.6 to 37.4 u. At 34.97 stands a heap of 76 small squares and at 36.97 a heap of 24. The bar is level on a "
            "foot at 35.45. A dashed mark in the middle between the two heaps, at 35.97, has the words not here.")
def seesaw(c):
    page(c, FULL, 2.75)
    y = 2.35

    def x(m):
        return 0.7 + 4.3 * (m - 34.6)

    c.path([(x(34.6), y), (x(37.4), y), (x(37.4), y + 0.18), (x(34.6), y + 0.18)], closed=True, color="ink", width=0.8, fill=tint("ink", 0.85))
    for n, m, ink in ((100 - N2, M1, LIGHT), (N2, M2, HEAVY)):
        for k in range(n):
            a, b = x(m) + S * (k % COLS - COLS / 2), y + 0.2 + S * (k // COLS)
            c.path([(a, b), (a + 0.9 * S, b), (a + 0.9 * S, b + 0.9 * S), (a, b + 0.9 * S)], closed=True, color=ink, width=0.5, fill=tint(ink, 0.4))
        top = y + 0.2 + S * ((n + COLS - 1) // COLS)
        c.text((x(m), top + 0.3), f"{n} atoms", pos="center", color=ink)
        c.label((x(m), y), f"{m:.2f}", pos="below", size="footnotesize", gap=4, tick=True, color=ink)
    f = x(FOOT)
    c.polygon([(f, y), (f - 0.42, y - 0.8), (f + 0.42, y - 0.8)], color=MEAN, fill=tint(MEAN, 0.3), width=1.0)
    c.text((f, y - 1.15), "level at 35.45 u", pos="center", color=MEAN)
    h = x((M1 + M2) / 2)
    c.segment((h, y - 0.15), (h, y + 1.4), color="muted", width=1.0, dash="dashed")
    c.text((h, y + 1.65), "the middle, 35.97: not here", pos="center", color="mutedtext", size="footnotesize")
    c.text((x(37.4), 0.35), "The smaller heap has the longer arm.", pos="left", gap=0, color="mutedtext")
