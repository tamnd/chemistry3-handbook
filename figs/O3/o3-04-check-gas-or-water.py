"""O3, Chapter 4, fig:sup-check-gas. Three ladders in equal steps, without labels. The order comes from the data."""

from _o3_04 import GREY, gas, page, pka, show, words

from chb.figlib import FULL, figure

H = 2.6
SIX = ("acetic acid", "phenol", "trifluoroethanol", "tert-butanol", "methanol", "water")
LADDERS = (("ladder 1", lambda a: gas(a)[0]), ("ladder 2", lambda a: pka(a)), ("ladder 3", lambda a: pka(a, "dmso")))


@figure("o3-04-check-gas-or-water", size=(FULL, H), kind="graph",
        alt="Three ladders with six rungs in equal steps, the best acid at the bottom. Ladder 1: acetic acid, phenol, trifluoroethanol, tert-butanol, methanol, water. Ladder 2: "
            "acetic acid, phenol, trifluoroethanol, water, methanol, tert-butanol. Ladder 3: acetic acid, phenol, trifluoroethanol, methanol, water, tert-butanol.")
def three(c):
    page(c, FULL, H)
    for k, (title, value) in enumerate(LADDERS):
        x = 0.35 + 4.45 * k
        words(c, x + 2.0, 6.15, title)
        for n, name in enumerate(sorted(SIX, key=value)):
            y = 0.95 + 0.88 * n
            c.segment((x, y), (x + 1.1, y), color=GREY, width=1.6)
            words(c, x + 1.25, y, show(name), pos="right")
    words(c, 6.73, 0.3, "equal steps: only the order counts", "mutedtext")
