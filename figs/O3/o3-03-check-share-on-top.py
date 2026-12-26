"""O3, Chapter 3: check share on top."""

from _o3_03 import BARRIER, dots
from _o3_03_draw import FULL, page, FULL_INK, GREY, np, words, figure


@figure("o3-03-check-share-on-top", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Three strips A, B and C with two hundred dots each over the angle from 0 to 360 degrees. In A the dots gather "
            "loosely at 60, 180 and 300 degrees. In B they stand in three narrow groups. In C they are spread evenly.")
def check_share_on_top(c):
    page(c, FULL, 2.35)
    for k, (name, hill, seed) in enumerate((("A", 4.5, 11), ("B", BARRIER, 12), ("C", 0, 13))):
        y = 4.55 - 1.45 * k
        c.rounded_rect(1.0, y, 13.0, y + 1.2, 0.05, color=GREY, width=0.7)
        words(c, 0.5, y + 0.6, name)
        rng = np.random.default_rng(seed + 100)
        for t in dots(hill, 200, seed):
            c.circle((1.0 + 12.0 * t / 360, y + 0.12 + 0.96 * rng.uniform()), 0.05, n=10, fill=FULL_INK, color=None)
    for t in range(0, 361, 60):
        c.segment((1.0 + t / 30, 1.65), (1.0 + t / 30, 1.52), color="ink", width=0.7)
        words(c, 1.0 + t / 30, 1.28, f"{t}", "mutedtext")
    words(c, 7.0, 0.7, "angle between the two halves, degrees; tops at 0, 120, 240 and 360")
