"""E1, Chapter 12, fig:pil-why-the-head. The place where the messenger is made, the nerve, and the feeling, without and with the substance."""

from _e1 import page
from _e1_12 import ACTIVE, SKIN, block, ellipse, hashed, tint, union, words

from chb.figlib import FULL, figure


@figure("e1-12-why-the-head-stops-hurting", size=(FULL, 2.5), kind="story",
        alt="Two rows with three stations: the sore place, the nerve and the feeling. In the upper row the sore place makes many messengers, the nerve sends many strokes and the face "
            "is sad. In the lower row the substance is at the sore place, there are three messengers, the nerve sends few strokes and the face is content.")
def head(c):
    page(c, FULL, 2.5)
    for x, t in ((3.95, "1  the sore place"), (8.05, "2  the nerve"), (11.75, "3  the feeling")):
        words(c, x, 6.05, t)
    for y, many, name in ((4.35, 13, "without"), (1.45, 3, "with the")):
        words(c, 0.1, y + 0.25, name, pos="right")
        words(c, 0.1, y - 0.2, "the substance" if many > 5 else "substance", pos="right")
        c.path(ellipse((3.95, y), 1.45, 1.15), closed=True, color="muted", width=0.9, fill=tint("#E08E79", 0.35 if many > 5 else 0.65))
        for n in range(many):
            a, r = 360 * n * 0.618, (0.3 + 0.7 * hashed(n, 3) ** 0.5)
            p = ellipse((3.95, y), 1.15 * r, 0.9 * r, a, a + 1, 1)[0] if many > 5 else ((3.6, y + 0.1), (4.3, y - 0.05), (3.95, y + 0.3))[n]
            c.path(ellipse(p, 0.12, 0.12, 90, 450, 5), closed=True, color="ink", width=0.5, fill=tint("#5B3E8C", 0.4))
        if many < 5:
            for n in range(7):
                a = 360 * (n + 0.5) / 7
                p = ellipse((3.95, y), 0.85, 0.62, a, a + 1, 1)[0]
                c.circle(p, 0.09, color="ink", width=0.5, fill=ACTIVE)
        union(c, [[(5.5, y - 0.1), (10.4, y - 0.1), (10.4, y + 0.1), (5.5, y + 0.1)], ellipse((5.55, y), 0.2, 0.2)], tint("#CA8A04", 0.4), "ink", 0.7)
        for k in range(12 if many > 5 else 3):
            u = 6.05 + (0.36 * k if many > 5 else 1.6 * k)
            c.segment((u, y + 0.25), (u, y + 0.75), color="ink", width=1.2)
        p = (11.75, y)
        c.circle(p, 1.05, color="muted", width=0.9, fill=SKIN)
        for m in (-1, 1):
            c.circle((p[0] + 0.36 * m, y + 0.2), 0.06, color="ink", fill="ink")
            c.segment((p[0] + 0.2 * m, y + (0.62 if many > 5 else 0.5)), (p[0] + 0.52 * m, y + (0.42 if many > 5 else 0.52)), color="ink", width=1.0)
        c.path(ellipse((p[0], y - 0.65), 0.4, 0.2, 20, 160) if many > 5 else ellipse((p[0], y - 0.35), 0.4, 0.22, 200, 340), color="ink", width=1.2)
    for k, (t, fill) in enumerate((("messenger", tint("#5B3E8C", 0.4)), ("substance", ACTIVE))):
        x = 6.0 + 2.6 * k
        if k:
            c.circle((x, 2.95), 0.09, color="ink", width=0.5, fill=fill)
        else:
            c.path(ellipse((x, 2.95), 0.12, 0.12, 90, 450, 5), closed=True, color="ink", width=0.5, fill=fill)
        words(c, x + 0.22, 2.95, t, pos="right", color="mutedtext")
    assert block
