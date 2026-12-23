"""E1, Chapter 12, fig:pil-two-in-water. Two invented tablets in water: at the start, after one minute, after two hours."""

from _e1 import page
from _e1_12 import COAT, glass, grain, grains, hashed, in_lens, lens, moved, tablet, tint, words

from chb.figlib import FULL, figure


@figure("e1-12-two-tablets-in-water", size=(FULL, 2.75), kind="drawing",
        alt="Two rows of three glasses. Upper row: a tablet lies whole at the start, is a heap of crumbs after one minute, and after two hours the water is "
            "cloudy with a thin layer of powder. Lower row: a tablet with a coat looks the same at all three times.")
def two_tablets(c):
    page(c, FULL, 2.75)
    xs = (3.55, 7.0, 10.45)
    for x, t in zip(xs, ("at the start", "after one minute", "after two hours"), strict=True):
        words(c, x + 1.1, 6.72, t)
    for y, name, kind in ((3.55, "no coat", 0), (0.25, "a coat that waits", 1)):
        words(c, 0.1, y + 1.5, name, pos="right")
        words(c, 0.1, y + 1.05, "falls apart at once" if not kind else "does nothing yet", pos="right", color="mutedtext")
        for k, x in enumerate(xs):
            cloudy = not kind and k == 2
            glass(c, x, y, 2.2, 2.75, 2.1, fill=tint("#B9A77F", 0.72) if cloudy else None)
            m = (x + 1.1, y + 0.36)
            if kind:
                c.path(lens(m, 1.3, 0.54), closed=True, color=COAT, width=1.8, fill=tint(COAT, 0.75))
            elif k == 0:
                tablet(c, m, 1.3, 0.54)
            elif k == 1:
                got = grains(in_lens((x + 1.1, y + 0.1), 1.9, 1.35), (x + 0.2, y + 0.12, x + 2.1, y + 0.9), 0.17, seed=3)
                for (p, q), ring, n in got:
                    if hashed(n, 5) > 0.12:
                        grain(c, moved(ring, 0.05 * (hashed(n, 1) - 0.5), 0.0), "active" if hashed(n, 2) < 0.3 else "helper", 0.3)
            else:
                for n in range(22):
                    a = x + 0.27 + 0.079 * n
                    c.circle((a, y + 0.11 + 0.05 * hashed(n, 4)), 0.05, color="#8A7A5C", width=0.3, fill=tint("#D9C7A0", 0.3))
