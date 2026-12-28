"""Q2, Chapter 5, fig:sad-problem-lists. Three shapes and their lists of wavenumbers, by HF/cc-pVDZ (Chapter 4 and data/Q2/ammonia-turn)."""
from _q2_05 import FULL, STRUT, ball, card, figure, lines, math, num, page, umbrella

LISTS = (("water, bent", (1776, 4113, 4212)), ("water, straight", (-1769, -1769, 4285, 4702)), ("ammonia, flat", (-972, 1668, 1668, 3801, 4036, 4036)))


@figure("q2-05-problem-two-waves-negative", size=(FULL, 2.12), aspect="auto", kind="drawing",
        alt="Three cards, each with a molecule and a list. Bent water: 1776, 4113, 4212. Straight water: −1769, −1769, 4285, 4702. Flat ammonia, seen a little from above: −972, 1668, 1668, 3801, 4036, 4036.")
def chart(c):
    page(c, FULL, 2.12)
    for i, (name, waves) in enumerate(LISTS):
        x = 0.25 + 4.45 * i
        card(c, x, 0.2, x + 4.1, 5.2, color="muted")
        lines(c, x + 2.05, 4.75, name)
        if i < 2:
            half = math.radians(104.5 / 2 if i == 0 else 90)
            top = (x + 1.4, 2.5 if i else 2.75)
            for s in (1, -1):
                q = (top[0] + 0.95 * s * math.sin(half), top[1] - 0.95 * math.cos(half))
                c.segment(top, q, color="#475569", width=3.0)
                ball(c, q, "H", 0.24)
            ball(c, top, "O", 0.33)
        else:
            umbrella(c, (x + 1.45, 2.4), h=0.01, scale=0.0105, tilt=28, rn=0.31, rh=0.23)
        for j, w in enumerate(waves):
            c.text((x + 3.7, 4.0 - 0.6 * j), STRUT + num(w, 0), pos="left", gap=0)
    assert [len(w) for _, w in LISTS] == [3, 4, 6]
