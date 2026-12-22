"""F3, Chapter 1, fig:val-scale-through-a-lens. Three masses on a scale that rounds to whole grams. The moving picture is
interactive/scale-through-a-lens."""

from _f3_01 import MEAN, READ, display, tint

from chb.figlib import FULL, figure

MASSES = (7.48, 7.52, 8.48)
SHOWN = [round(m) for m in MASSES]
assert SHOWN == [7, 8, 8]


@figure("f3-01-scale-through-a-lens", size=(FULL, 2.3), kind="drawing",
        alt="A line of masses from 7 to 9 grams, cut into the pieces that a scale shows as 7, 8 and 9 grams. The pieces meet at 7.5 "
            "and 8.5. Three masses are marked. 7.48 grams is just left of the first border and gives 7 g. 7.52 grams is just right of "
            "it and gives 8 g. 8.48 grams is at the far end of the same piece and also gives 8 g.")
def scale_through_a_lens(c):
    def x(m):
        return 10.0 * (m - 7)

    for a, b, words, k in ((7, 7.5, "shown as 7 g", 0.88), (7.5, 8.5, "shown as 8 g", 0.6), (8.5, 9, "shown as 9 g", 0.88)):
        c.polygon([(x(a), 0), (x(b), 0), (x(b), 1.0), (x(a), 1.0)], color=None, fill=tint(READ, k))
        c.text((x((a + b) / 2), 0.5), words, pos="center")
    c.segment((x(7), 0), (x(9), 0), width=0.8)
    for k in range(21):
        long = k % 5 == 0
        c.segment((x(7 + k / 10), 0), (x(7 + k / 10), -0.35 if long else -0.2), width=0.7 if long else 0.5)
    for t in (7, 7.5, 8, 8.5, 9):
        c.text((x(t), -0.8), f"{t:g} g", pos="center", size="footnotesize")
    for m, s, at in zip(MASSES, SHOWN, (2.4, 7.6, 14.8), strict=True):
        c.segment((x(m), 0), (x(m), 1.5), color=MEAN, width=1.5)
        c.segment((x(m), 1.5), (at, 2.5), color=MEAN, width=0.8)
        c.text((at, 2.95), f"mass {m:.2f} g", pos="center", color=MEAN)
        display(c, at, 4.0, f"{s} g", w=2.2, h=1.1)
