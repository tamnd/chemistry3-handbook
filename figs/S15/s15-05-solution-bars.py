"""S15, Chapter 5, fig:pct-solution-bars. The bars of the problem, with the shares by number of atoms filled in."""

from _s15 import page
from _s15_05 import hue, molar, shares, shares_bar, words

from chb.figlib import FULL, figure

GASES = ((1, "C", 4, "16.0"), (2, "N", 3, "17.0"))
assert [f"{v:.1f}" for _, s, n, _ in GASES for v in shares({s: 1, "H": n}).values()] == ["74.9", "25.1", "82.2", "17.8"]
assert [f"{molar({s: 1, 'H': n}):.1f}" for _, s, n, _ in GASES] == ["16.0", "17.0"]


@figure("s15-05-solution-bars", size=(FULL, 2.6), kind="drawing",
        alt="Gas 1: by mass C has 74.9 and H 25.1 percent, by number C has 1 of 5 and H 4 of 5. Gas 2: by mass N has 82.2 and H 17.8 percent, by number N has 1 of 4 and H 3 of 4.")
def f(c):
    page(c, FULL, 2.6)
    for y, (k, s, n, m) in zip((3.45, 0.2), GASES, strict=True):
        p = [v / 100 for v in shares({s: 1, "H": n}).values()]
        words(c, 0.2, y + 2.55, f"gas {k}, {m} g/mol", pos="right", gap=0)
        words(c, 1.05, y + 1.75, "by mass")
        shares_bar(c, 2.3, y + 1.4, 10.8, [(p[0], rf"{s}: {100 * p[0]:.1f}\,\%", hue(s, 0.5)), (p[1], rf"H: {100 * p[1]:.1f}\,\%", "white")], h=0.7)
        words(c, 1.05, y + 0.45, "by number")
        shares_bar(c, 2.3, y + 0.1, 10.8, [(1 / (n + 1), f"{s}: 1 of {n + 1}", hue(s, 0.5)), (n / (n + 1), f"H: {n} of {n + 1}", "white")], h=0.7)
