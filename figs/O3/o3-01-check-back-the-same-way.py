"""O3, Chapter 1: check back the same way."""

from _o3_01 import IN, OUT, frame, math, page, words

from chb.figlib import FULL, figure

def humps(c, x, y, tops, **kw):
    n, out = len(tops), []
    for i in range(81):
        s = i / 80
        k = min(n - 1, int(s * n))
        u = s * n - k
        out.append((x + 2.6 * s, y + 0.18 * (1 - s) + tops[k] * math.sin(math.pi * u) ** 2 + (0.3 if n == 2 else 0) * math.sin(math.pi * s) ** 2))
    c.path(out, color="ink", width=1.3, **kw)


@figure("o3-01-check-back-the-same-way", size=(FULL, 2.1), aspect="auto", kind="energy-profile",
        alt="Three pairs of profiles, the way there above and the way back below. Pair 1: there over two passes with a valley "
            "between, and back over the same two passes. Pair 2: there over two passes, and back over one other pass. Pair 3: there "
            "over two ways, 90 percent on the solid one and 10 percent on the dashed one, and back with the same shares.")
def check_back_the_same_way(c):
    page(c, FULL, 2.1)
    for k in range(3):
        x0 = 0.12 + 4.52 * k
        frame(c, x0, 0.15, x0 + 4.32, 5.2, k=0.97)
        words(c, x0 + 0.35, 4.8, str(k + 1), "mutedtext")
        c.segment((x0 + 0.2, 2.6), (x0 + 4.12, 2.6), color="muted", width=0.5)
        for y, t, ink in ((2.95, "there", IN), (0.45, "back", OUT)):
            x = x0 + 1.4
            words(c, x0 + 0.65, y + 0.55, t, ink)
            a, b = ((x0 + 0.3, y + 0.15), (x0 + 1.0, y + 0.15))
            c.arrow(*((a, b) if t == "there" else (b, a)), color=ink, width=1.0)
            if k < 2:
                humps(c, x, y, (1.0, 1.35) if k == 0 or t == "there" else (1.05,))
            else:
                humps(c, x, y, (0.75,))
                humps(c, x, y, (1.45,), dash="dashed")
                words(c, x + 1.3, y + 0.32, "90 \\%")
                words(c, x + 1.95, y + 1.5, "10 \\%", pos="right")
