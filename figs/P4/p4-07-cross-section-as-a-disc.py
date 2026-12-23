"""P4, Chapter 7, fig:hit-disc. Two balls that touch, and the one disc with the radius d that does the same work for a point."""

from _p4_07 import INK, ONE, OTHER, SMALL, WIDE, ball, both, math, page, text

from chb.figlib import figure

H, R0 = 2.35, 0.78


@figure("p4-07-cross-section-as-a-disc", size=(WIDE, H), kind="drawing",
        alt="Left: two equal balls touch, and the distance of their centres is d. Right: a disc with the radius d and the area sigma. One point falls on the disc, and one falls beside it. A "
            "dashed circle inside the disc, with a quarter of its area, is the shadow of one ball.")
def disc(c):
    page(c, WIDE, H)
    y, x = 3.15, 1.35
    ball(c, x, y, R0, ONE, centre=True)
    ball(c, x + 2 * R0, y, R0, OTHER, centre=True)
    both(c, (x, y + 1.15), (x + 2 * R0, y + 1.15), r"$d=r_1+r_2$", INK)
    for u in (x, x + 2 * R0):
        c.segment((u, y), (u, y + 1.25), color="muted", width=0.5)
    text(c, x + R0, 0.85, "two balls that touch", INK, size=SMALL)
    text(c, 4.65, y, "does the", "muted", size=SMALL)
    text(c, 4.65, y - 0.4, "same as", "muted", size=SMALL)
    q = 8.1
    ball(c, q, y, 2 * R0, INK, 0.88, 1.2, centre=True)
    c.circle((q, y), R0, color=ONE, width=0.8, dash="dashed")
    a = math.radians(38)
    c.arrow((q, y), (q + 2 * R0 * math.cos(a), y + 2 * R0 * math.sin(a)), color=INK, width=0.9)
    text(c, q + 0.42, y + 0.68, r"$d$", INK)
    text(c, q, y - 1.18, r"$\sigma=\pi d^2$", INK)
    for px, py, word, side in ((q - 1.05, y + 0.05, "hits", "above"), (q + 1.98, y - 0.5, "misses", "below")):
        c.point((px, py), color=ONE, r=2.2)
        text(c, px, py, word, ONE, side, gap=4, size=SMALL)
    c.segment((q - 0.45, y - 0.62), (q - 1.75, y - 1.55), color=ONE, width=0.5)
    text(c, q - 1.8, y - 1.6, "shadow of one ball", ONE, "left", gap=1, size=SMALL)
    text(c, q, 0.85, "one disc and a point", INK, size=SMALL)
