"""E1, Chapter 7, fig:bak-watch-one-bubble. One bubble at five equal steps of time. Its width grows evenly, and its speed grows as the square of the width."""

from _e1_07 import WATER, page

from chb.figlib import BACK, FILL, WIDE, figure, tint

H = 3.3
R0, GROW, STEPS, DEEP = 0.05, 0.085, 5, 6.4                          # cm on the page, cm for one step


def radius(k):
    return R0 + GROW * k


def climb(k, n=2000):
    """The way after k steps, in units of the last one: the sum of the squares of the width."""
    return sum(radius(k * (i + 0.5) / n) ** 2 for i in range(n)) * k / n


UP = [DEEP * climb(k) / climb(STEPS - 1) for k in range(STEPS)]
assert all(q > p for p, q in zip([b - a for a, b in zip(UP, UP[1:], strict=False)], [b - a for a, b in zip(UP[1:], UP[2:], strict=False)], strict=False))
assert abs((radius(4) / radius(2)) - 0.39 / 0.22) < 0.01


@figure("e1-07-watch-one-bubble", size=(WIDE, H), kind="drawing",
        alt="A glass with one bubble drawn at five moments. At the bottom the bubble is a point. Higher up it is wider each time by the same amount, and the distances between "
            "the pictures grow. The last one is near the surface.")
def watch_one_bubble(c):
    page(c, WIDE, H)
    c.path([(3.4, 0.4), (7.4, 0.4), (7.4, 7.7), (3.4, 7.7)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
    c.segment((3.4, 7.7), (7.4, 7.7), color=WATER, width=0.9)
    c.path([(3.4, 8.2), (3.4, 0.4), (7.4, 0.4), (7.4, 8.2)], color="ink", width=1.4)
    for k, up in enumerate(UP):
        r, y = radius(k), 0.5 + up
        c.circle((5.4, y), r, n=64, color="muted", width=0.9, fill="white", layer=FILL)
        if k > 1:
            c.text((7.6, y), f"after {k} steps", pos="right", gap=0)
            c.segment((5.4 + r + 0.08, y), (7.55, y), color="muted", width=0.5, dash="dashed")
    c.text((3.2, 6.0), "wide: fast", pos="left", gap=0, color="mutedtext")
    c.text((3.2, 0.7), "small: slow", pos="left", gap=0, color="mutedtext")
