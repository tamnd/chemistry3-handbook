"""O3, Chapter 14: cold tube."""

from _o3_14_draw import FULL, page, GREY, np, OUT, tint, words, figure


@figure("o3-14-cold-tube", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="A narrow glass tube with a sample stands in the hole of a round magnet. Arrows show cold gas that flows from "
            "below around the tube. A line leads from the coil at the tube to a screen with a spectrum.")
def cold_tube(c):
    page(c, FULL, 2.75)
    for s in (-1, 1):
        c.rounded_rect(4.6 + s * 2.35 - 1.35, 1.2, 4.6 + s * 2.35 + 1.35, 5.6, 0.15, fill=tint(GREY, 0.75), color=GREY, width=1.0)
    words(c, 2.25, 3.4, "magnet")
    words(c, 6.95, 3.4, "magnet")
    c.path([(4.25, 6.6), (4.25, 2.2), (4.38, 1.92), (4.6, 1.8), (4.82, 1.92), (4.95, 2.2), (4.95, 6.6)], color=GREY, width=1.4)
    c.polygon([(4.31, 3.9), (4.31, 2.25), (4.42, 2.0), (4.6, 1.9), (4.78, 2.0), (4.89, 2.25), (4.89, 3.9)], fill="#DCEAF7", color=None, layer=1)
    for y in (2.7, 3.0, 3.3):
        c.path([(4.1, y - 0.05), (4.6, y - 0.14), (5.1, y - 0.05)], color=OUT, width=1.3)
    for x in (3.85, 5.35):
        c.arrow((x, 0.75), (x, 2.2), color="#1D4ED8", width=1.0)
    words(c, 4.6, 0.4, "cold gas", "#1D4ED8")
    words(c, 5.2, 6.35, "the sample", "ink", "right")
    c.arrow((5.25, 6.2), (4.75, 3.7), color="ink", width=0.7)
    c.path([(5.1, 2.95), (5.5, 2.95), (5.5, 5.9), (9.4, 5.9), (9.4, 5.0)], color=OUT, width=0.9)
    words(c, 7.4, 6.15, "coil", OUT)
    c.rounded_rect(8.75, 1.9, 13.1, 5.0, 0.12, color=GREY, width=1.1)
    f = np.linspace(0, 1, 260)
    e = sum(h / (1 + ((f - p) / 0.008) ** 2) for p, h in ((0.2, 1.0), (0.72, 0.75), (0.84, 1.0)))
    c.path([(9.0 + 3.85 * a, 2.35 + 1.9 * b) for a, b in zip(f, e, strict=True)], color="ink", width=1.1)
    words(c, 10.9, 1.5, "a spectrum", "mutedtext")
