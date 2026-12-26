"""P6, Chapter 14, fig:top-half-of-touches. Eight pairs of HI that touch in all ways; four of them are marked."""

from _p6_14 import BACK, FULL, GREY, page, rect, SMALL, two_atoms, WAY, words

from chb.figlib import figure


@figure("p6-14-half-of-the-touches", size=(FULL, 2.6), kind="particles",
        alt="Eight pairs of molecules H-I that touch in different ways. Four pairs stand in blue frames, four in grey dashed frames. "
        "Above it: about every second touch would be enough.")
def f(c):
    page(c, FULL, 2.6)
    ways = ((0, 180, 0), (90, 90, 1), (40, 220, 1), (0, 0, 0), (90, 270, 1), (150, 20, 0), (60, 120, 1), (270, 270, 0))
    assert sum(w[2] for w in ways) == 4
    for i, (a, b, good) in enumerate(ways):
        x, y = 1.8 + 3.28 * (i % 4), 4.3 - 2.35 * (i // 4)
        rect(c, x - 1.45, y - 1.05, x + 1.45, y + 1.05, color=WAY if good else GREY, fill=WAY if good else None, k=0.9, width=1.6 if good else 0.7,
             layer=BACK)
        lean = {0: 0.62, 150: 0.52}.get(a, 0.45)
        two_atoms(c, x - lean, y, "H", "I", turn=a, r=0.36)
        two_atoms(c, x + lean, y, "H", "I", turn=b, r=0.36)
    words(c, 6.7, 6.05, "blue: enough for the measured factor, if we knew which ones", size=SMALL, color=WAY)
    words(c, 6.7, 0.45, "which touches are right is invented; only ``about one half'' is measured", size=SMALL, color=GREY)
