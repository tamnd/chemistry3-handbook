"""O3, Chapter 10, fig:may-chain. A model of the chain: short pieces of lines that share cations."""

from _o3_10 import CENTRE, GREY, IN, OUT, PURPLE, UNDER, dots, model, page, plot, spot, tint, words

from chb.figlib import FULL, figure

H = 3.1
CATS = [-14, -11.5, -9, -6.5, -4, -1.5, 1, 3.5]
FOUR = ((15.6, 0.62, IN, "strong"), (10.4, 0.7, PURPLE, ""), (5.6, 0.8, OUT, ""), (0.6, 0.95, CENTRE, "weak"))
LOW, HIGH = -1.6, 5.2


@figure("o3-10-chain-of-overlaps", size=(FULL, H), kind="graph",
        alt="Eight cations stand along the axis from calm to hot. Four partners have short pieces of lines, one after another, between a floor and a roof of what can be measured. "
            "Each piece shares two cations with the next one.")
def chain(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.6, 6.8), (-16, 5), (-4, 8), (), range(-4, 9, 2), "")
    a, b = spot(f, -16, LOW), spot(f, 5, HIGH)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GREY, 0.88), color=None, layer=UNDER)
    words(c, b[0] - 0.1, b[1] + 0.3, "too fast for a mixer", "mutedtext", "left")
    words(c, a[0] + 0.15, a[1] - 0.3, "too slow to wait for", "mutedtext", "right")
    for k, e in enumerate(CATS):
        x = spot(f, e, -4)
        c.segment(x, spot(f, e, 8), color=tint(GREY, 0.55), width=0.6, dash="dashed")
        words(c, x[0], x[1] - 0.33, str(k + 1), "mutedtext")
    words(c, 6.9, 0.45, "cations, from calm to hot")
    for n, s, ink, t in FOUR:
        pts = [(e, s * (n + e)) for e in CATS if LOW < s * (n + e) < HIGH]
        f.curve(lambda e, n=n, s=s: s * (n + e), pts[0][0] - 0.5, pts[-1][0] + 0.5, color=ink, width=1.6)
        dots(c, f, pts, ink)
        if t:
            p = spot(f, *pts[0 if t == "weak" else -1])
            words(c, p[0] + (0.7 if t == "weak" else -0.2), p[1] + (-0.35 if t == "weak" else 0.35), t + " partner", ink, "right" if t == "weak" else "left")
    model(c, 12.5, 6.5)
