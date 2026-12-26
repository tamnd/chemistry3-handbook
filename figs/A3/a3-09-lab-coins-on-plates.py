"""A3, Chapter 9, fig:clm-lab-road. A road of eleven boxes with counters."""

from _a3_09 import EXTRA, FIRST, GREY, STEEL, UNDER, np, page, tint, words
from chb.figlib import FULL, figure

H = 2.8


@figure("a3-09-lab-coins-on-plates", size=(FULL, H), kind="drawing",
        alt="A road of three taped sheets with eleven boxes, numbered from 0 to 10. After three rounds counters lie in the boxes 0 to 3: five, "
            "fourteen, sixteen and five. Some of them have a dot on top. A small arrow leads from each heap with dots into the next box.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(5)
    w, x0, y0, y1 = 1.17, 0.3, 1.9, 5.2
    for k in range(3):
        a, b = x0 + w * (0, 4, 8)[k], x0 + w * (4, 8, 11)[k]
        c.polygon([(a, y0 - 0.25), (b, y0 - 0.25), (b, y1 + 0.25), (a, y1 + 0.25)], fill=tint(STEEL, 0.93), color=GREY, width=0.8, layer=UNDER)
    for k in range(11):
        c.polygon([(x0 + w * k + 0.05, y0), (x0 + w * (k + 1) - 0.05, y0), (x0 + w * (k + 1) - 0.05, y1), (x0 + w * k + 0.05, y1)], fill="white", color="ink", width=0.9)
        words(c, x0 + w * (k + 0.5), 1.25, str(k))
    for k, n in enumerate((5, 14, 16, 5)):
        dots = rng.permutation([1] * round(n / 2) + [0] * (n - round(n / 2)))
        for j in range(n):
            x, y = x0 + w * k + 0.25 + 0.335 * (j % 3), y0 + 0.28 + 0.42 * (j // 3)
            c.circle((x, y), 0.15, fill=tint(FIRST, 0.55 if dots[j] else 0.95), color=FIRST, width=0.8)
            if dots[j]:
                c.circle((x, y), 0.055, fill="ink", color="ink")
        c.arc((x0 + w * (k + 1), y1 + 0.3), 0.45, 25, 155, color=EXTRA, width=1.2)
        c.arrow((x0 + w * (k + 1) + 0.39, y1 + 0.52), (x0 + w * (k + 1) + 0.44, y1 + 0.32), color=EXTRA, width=1.2)
    words(c, 5.9, 6.1, "a dot on top: on into the next box", EXTRA, "right")
    words(c, 6.7, 0.6, "three sheets with tape between them, 40 counters", "mutedtext")
