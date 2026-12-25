"""A3, Chapter 8, fig:ppr-two-hills. The shares 0.4 and 0.5 after 50, 100 and 390 steps."""

from _a3_08 import FIRST, SECOND, UNDER, bell, math, np, page, plot, spot, tint, words

from chb.figlib import FULL, figure

H = 3.6


@figure("a3-08-two-hills-part", size=(FULL, H), kind="graph",
        alt="Three rows with two hills each, against the cup. After 50 steps the hills at 20 and 25 lie over each other. After 100 steps, at 40 and 50, they still "
            "overlap. After 390 steps, at 156 and 195, there is a clean gap between them, although both are wider.")
def part(c):
    page(c, FULL, H)
    for r, (n, y) in enumerate(((50, 6.45), (100, 3.95), (390, 1.35))):
        f = plot(c, (2.6, y, 12.9, y + 1.95), (0, 240), (0, 0.12 if r == 0 else 0.085 if r == 1 else 0.044), range(0, 241, 40), (), "cup" if r == 2 else "", grid=False)
        for p, ink in ((0.5, SECOND), (0.4, FIRST)):
            m, s = n * p, math.sqrt(n * p * (1 - p))
            pts = [spot(f, x, bell(x, m, s)) for x in np.linspace(max(0, m - 4 * s), m + 4 * s, 90)]
            c.polygon([(pts[0][0], y), *pts, (pts[-1][0], y)], fill=tint(ink, 0.65), color=None, layer=UNDER)
            c.path(pts, color=ink, width=1.7, dash="solid" if p == 0.4 else "densely dashed")
        words(c, 0.2, y + 1.2, f"{n} steps", pos="right")
        words(c, 0.2, y + 0.75, f"gap {n * 0.1:.0f} cups", "mutedtext", "right")
    words(c, 9.2, 5.35, "share 0.4", FIRST, "right")
    c.segment((8.5, 5.35), (9.05, 5.35), color=FIRST, width=1.7)
    words(c, 9.2, 4.85, "share 0.5", SECOND, "right")
    c.segment((8.5, 4.85), (9.05, 4.85), color=SECOND, width=1.7, dash="densely dashed")
