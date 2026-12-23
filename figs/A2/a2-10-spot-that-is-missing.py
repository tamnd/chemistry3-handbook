"""A2, Chapter 10, fig:crs-missing. The share |sin(pi J t)| of the signal that goes over, with t = 0.0625 s."""

from _a2_10 import FULL, GREY, HMBC, STRUT, WRONG, figure, math, page, tint


@figure("a2-10-spot-that-is-missing", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A curve over the coupling J from 0 to 18 Hz. The share that goes over is 0 at 0 Hz, 0.20 at 1 Hz, 0.38 at 2 Hz, 0.71 at 4 Hz and 1.00 at 8 Hz, and "
            "falls to 0 at 16 Hz. The range below 2 Hz is shaded and marked: weak or missing.")
def missing(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 1.5, 12.9, 1.35, 6.3

    def at(j, s):
        return x0 + (x1 - x0) * j / 18, y0 + (y1 - y0) * s / 1.1

    c.polygon([at(0, 0), at(2, 0), at(2, 1.1), at(0, 1.1)], color=None, fill=tint(WRONG, 0.88))
    c.text(((at(0, 0)[0] + at(2, 0)[0]) / 2, 6.0), STRUT + "weak", color=WRONG)
    c.text(((at(0, 0)[0] + at(2, 0)[0]) / 2, 5.55), STRUT + "or none", color=WRONG)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for j in range(0, 19, 2):
        c.tick(at(j, 0), (0, 1), length=5)
        c.label(at(j, 0), str(j), pos="below", size="footnotesize", gap=3.4, tick=True)
    for s in (0, 0.5, 1):
        c.tick(at(0, s), (1, 0), length=5)
        c.label(at(0, s), f"{s:g}", pos="left", size="footnotesize", gap=3.4, tick=True)
    c.segment(at(0, 1), at(18, 1), color=GREY, width=0.4, dash="dashed")

    def share(j):
        return abs(math.sin(math.pi * j * 0.0625))

    c.path([at(0.06 * k, share(0.06 * k)) for k in range(301)], color=HMBC, width=2)
    for j, dx, dy, side in ((1, 0.15, -0.05, "right"), (2, 0.15, -0.05, "right"), (4, 0.15, -0.05, "right"), (8, 0, -0.35, None)):
        x, y = at(j, share(j))
        c.circle((x, y), 0.09, n=32, color=HMBC, fill=HMBC)
        words = STRUT + f"{j} Hz: {share(j):.2f}"
        if side:
            c.text((x + dx, y + dy), words, pos=side, gap=0)
        else:
            c.text((x + dx, y + dy), words)
    c.text((x1 - 0.2, 4.6), STRUT + "over and back again", pos="left", gap=0, color="mutedtext")
    c.text(((x0 + x1) / 2, 0.35), STRUT + "coupling $J$ in Hz")
    c.text((x0 - 0.9, 6.6), STRUT + "share that goes over", pos="right", gap=0)
