"""E1, Chapter 12, fig:pil-half-of-what. Sixteen portions, and half of them leave in each step."""

from _e1 import page
from _e1_12 import ACTIVE, words

from chb.figlib import FULL, figure

LEFT = [16, 8, 4, 2, 1]
assert all(a == 2 * b for a, b in zip(LEFT, LEFT[1:], strict=False))


@figure("e1-12-half-of-what-is-there", size=(FULL, 1.5), kind="drawing",
        alt="Five columns of portions. The first has 16 dark balls, then 8, 4, 2 and 1. Empty rings show those that left in this step: 8, 4, 2 and 1.")
def half(c):
    page(c, FULL, 1.5)
    c.segment((0.3, 0.95), (13.1, 0.95), color="ink", width=0.8)
    for k, n in enumerate(LEFT):
        x = 1.55 + 2.6 * k
        before = LEFT[k - 1] if k else 16
        for i in range(before):
            p = (x - 0.62 + 0.42 * (i % 4), 1.2 + 0.42 * (i // 4))
            if i < n:
                c.circle(p, 0.17, color="ink", width=0.5, fill=ACTIVE)
            else:
                c.circle(p, 0.16, color="muted", width=0.7, fill="white")
        words(c, x, 0.6, str(n))
        words(c, x, 0.18, "at the start" if not k else f"{k} half-life" if k == 1 else f"{k} half-lives", color="mutedtext")
        if k:
            words(c, x, 3.25, f"{before - n} leave" + "s" * (before - n == 1), color="mutedtext")
            c.arrow((x - 1.6, 1.4), (x - 0.98, 1.4), color="ink", width=0.9)
