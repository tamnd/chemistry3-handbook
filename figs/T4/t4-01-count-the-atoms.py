"""T4, Chapter 1, Section 2. The sum of Perkin with every atom counted."""

from _t4_01 import CARBON, FULL, HYDROGEN, NITROGEN, OXYGEN, figure, hook, page, panel, words

H = 2.85
ROWS = [("C", CARBON, 5.35), ("H", HYDROGEN, 3.75), ("N", NITROGEN, 2.35), ("O", OXYGEN, 1.4)]
LEFT = {"C": [10, 10], "H": [13, 13], "N": [1, 1], "O": [0, 0, 3]}
RIGHT_ = {"C": [20], "H": [24, 2], "N": [2], "O": [2, 1]}
assert {k: sum(v) for k, v in LEFT.items()} == {k: sum(v) for k, v in RIGHT_.items()} == {"C": 20, "H": 26, "N": 2, "O": 3}


def balls(c, x, y, n, colour, wide):
    """n balls with the middle of the group at (x, y), in rows of `wide`."""
    rows = (n + wide - 1) // wide
    for k in range(n):
        i, j = k % wide, k // wide
        m = min(wide, n - j * wide)
        c.circle((x + 0.29 * (i - (m - 1) / 2), y + 0.29 * ((rows - 1) / 2 - j)), 0.125, color="ink", width=0.6, fill=colour)


@figure("t4-01-count-the-atoms", size=(FULL, H), kind="drawing",
        alt="Two panels with balls for atoms. On the left two groups of 10 carbon, 13 hydrogen and 1 nitrogen, and 3 oxygen. On the right quinine with 20 carbon, 24 hydrogen, 2 nitrogen and 2 oxygen, and water with 2 hydrogen and 1 oxygen. Both sides have 20 carbon, 26 hydrogen, 2 nitrogen and 3 oxygen, and a hook stands at each row.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 6.35, 7.1)
    panel(c, 7.1, 0.1, 13.35, 7.1)
    for x, t in ((1.75, r"$\mathrm{C_{10}H_{13}N}$"), (3.75, r"$\mathrm{C_{10}H_{13}N}$"), (5.6, r"$3\,\mathrm{O}$"), (9.35, "quinine"), (12.15, "water")):
        words(c, x, 6.55, t)
    for k, colour, y in ROWS:
        for x in (0.45, 7.45):
            words(c, x, y, k)
        for x, n in zip((1.75, 3.75, 5.6), LEFT[k]):
            balls(c, x, y, n, colour, 5 if k == "H" else 5)
        for x, n in zip((9.35, 12.15), RIGHT_[k]):
            balls(c, x, y, n, colour, 8 if k == "H" else 7)
        n = sum(LEFT[k])
        words(c, 6.72, y + 0.25, str(n))
        hook(c, 6.72, y - 0.2, 0.14)
    words(c, 3.2, 0.5, "what he had")
    words(c, 10.2, 0.5, "what he hoped for")
