"""O3, Chapter 10, fig:may-factor. Thirteen constants, foretold and measured, on two scales of powers of ten."""

from _o3_10 import CENTRE, GREY, IN, UNDER, math, page, plot, rows, spot, tint, words

from chb.figlib import FULL, figure

H = 3.3
INK = {"1": IN, "2": CENTRE}


@figure("o3-10-factor-of-the-estimate", size=(FULL, H), kind="graph",
        alt="Thirteen points near the line of a perfect hit, over eight powers of ten. All of them lie inside the inner band, which is a factor of 10 to each side. The outer band "
            "is a factor of 100.")
def factor(c):
    page(c, FULL, H)
    f = plot(c, (1.4, 1.25, 8.2, 7.35), (-4, 5), (-4, 5), range(-4, 6), range(-4, 6), r"$\lg k$, foretold", r"$\lg k$, measured", grid=False)
    for w, k in ((2, 0.88), (1, 0.74)):
        c.polygon([spot(f, *p) for p in ((-4, -4), (-4, -4 + w), (5 - w, 5), (5, 5), (5, 5 - w), (-4 + w, -4))], fill=tint(GREY, k), color=None, layer=UNDER)
    c.segment(spot(f, -4, -4), spot(f, 5, 5), color="ink", width=1.0)
    for r in rows("foretold"):
        p = spot(f, math.log10(float(r["foretold"])), math.log10(float(r["measured"])))
        if r["group"] == "1":
            c.circle(p, 0.1, fill=IN, color="white", width=0.5)
        else:
            c.polygon([(p[0] - 0.12, p[1]), (p[0], p[1] + 0.12), (p[0] + 0.12, p[1]), (p[0], p[1] - 0.12)], fill=CENTRE, color="white", width=0.5)
    c.circle((8.8, 6.4), 0.1, fill=IN, color=IN, width=0.5)
    words(c, 9.05, 6.4, "first group of partners", IN, "right")
    c.polygon([(8.68, 5.8), (8.8, 5.92), (8.92, 5.8), (8.8, 5.68)], fill=CENTRE, color=CENTRE, width=0.5)
    words(c, 9.05, 5.8, "second group", CENTRE, "right")
    for y, k, t in ((4.9, 0.74, "less than a factor of 10"), (4.3, 0.88, "less than a factor of 100")):
        c.rounded_rect(8.6, y - 0.16, 9.0, y + 0.16, 0.04, color=GREY, width=0.5, fill=tint(GREY, k))
        words(c, 9.15, y, t, pos="right")
    words(c, 8.6, 3.2, "worst miss: a factor of 4.2", pos="right")
