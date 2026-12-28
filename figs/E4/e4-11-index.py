"""E4, Chapter 11, Section 2: the saturation index as a scale, against the pH, and what it does not promise."""

from _e4_gwt import (
    BACK,
    BROWN,
    CLAY,
    FILL,
    FULL,
    GREEN,
    GREY,
    INK,
    MARK,
    PALE,
    WATER,
    Plot,
    W,
    ball,
    bold,
    card,
    crystal,
    drop,
    figure,
    lines,
    page,
    rect,
    ring,
    short_index,
    signed,
    tint,
    way,
    words,
)


@figure("e4-11-three-signs", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A scale of the saturation index from minus one to plus one. At pH 6.50 the water of the example stands at minus 0.45 and can dissolve calcite. At pH 6.95 it stands at zero and is full. At pH 7.50 it stands at plus 0.55 and holds too much.")
def three_signs(c):
    """E4, Chapter 11, fig:gwt-three-signs."""
    page(c, FULL, 2.2)
    mid, unit, y = W / 2, 5.6, 2.55
    x = lambda s: mid + unit * s  # noqa: E731
    rect(c, x(-1), y - 0.2, x(0), y + 0.2, color=None, fill=tint(WATER, 0.55), layer=BACK)
    rect(c, x(0), y - 0.2, x(1), y + 0.2, color=None, fill=tint(BROWN, 0.50), layer=BACK)
    c.segment((x(-1), y - 0.2), (x(1), y - 0.2), width=1.0)
    for s in (-1, -0.5, 0, 0.5, 1):
        c.segment((x(s), y - 0.2), (x(s), y - 0.34), width=0.8)
        words(c, x(s), y - 0.62, signed(s, "{:+.1f}"), size="footnotesize", tick=True)
    words(c, mid, 1.35, "saturation index of calcite, SI")
    for ph, name, color in ((6.5, "can dissolve calcite", WATER), (6.95, "is full", INK), (7.5, "holds too much", BROWN)):
        s = round(short_index(ph), 2) + 0.0
        c.segment((x(s), y + 0.05), (x(s), y + 1.0), color=color, width=1.2, layer=MARK)
        ring(c, (x(s), y), color)
        words(c, x(s), y + 1.3, signed(s, "{:+.2f}") if s else "0", color=color)
        words(c, x(s), y + 1.8, f"pH {ph:.2f}", color=color)
        bold(c, x(s), y + 2.35, name, color=color)
    words(c, W / 2, 0.45, "80 mg/L of calcium, 244 mg/L of hydrogencarbonate, 25 °C; computed", color=GREY)


@figure("e4-11-index-against-ph", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The saturation index of one water against its pH, from 6.5 to 8.5. A straight line rises by one for each unit of pH. It crosses zero at pH 6.95 and reaches plus 1.23 at pH 8.18.")
def index_ph(c):
    """E4, Chapter 11, fig:gwt-index-ph."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.3, 12.9, 6.6), (6.5, 8.5), (-0.6, 1.6))
    p.field([(6.5, -0.6), (8.5, -0.6), (8.5, 0), (6.5, 0)], tint(WATER, 0.85))
    p.field([(6.5, 0), (8.5, 0), (8.5, 1.6), (6.5, 1.6)], tint(BROWN, 0.88))
    p.line((6.5, 0), (8.5, 0), width=1.0)
    p.axes((6.5, 7, 7.5, 8, 8.5), (-0.5, 0, 0.5, 1, 1.5), "pH", "saturation index of calcite, SI", fx="{:.1f}", fy="{:.1f}")
    p.line((6.5, short_index(6.5)), (8.5, short_index(8.5)), width=2.0)
    for ph, text, dx, dy in ((6.95, "full at pH 6.95", 0.25, -0.35), (8.18, "+1.23 at pH 8.18", -0.25, 0.3)):
        s = short_index(ph)
        u, v = p.at(ph, s)
        c.segment(p.at(ph, -0.6), (u, v), color=GREY, width=0.8, dash="dashed")
        ring(c, (u, v))
        words(c, u + dx, v + dy, text, pos="right" if dx > 0 else "left")
    p.text(6.6, 1.2, "holds too much: calcite can grow", pos="right", color=BROWN)
    p.text(8.1, -0.35, "calcite can dissolve", pos="left", color=WATER)


@figure("e4-11-zero-is-no-promise", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Four cards. A slow mineral: dolomite has an index of plus 1.58 and still hardly ever falls out. A coat: calcite under rust does not meet the hungry water. No start: a water holds too much, and there is no crystal to grow on. A wrong pH: the bottle lost its gas on the way, and the index of the laboratory is too high.")
def zero(c):
    """E4, Chapter 11, fig:gwt-zero."""
    page(c, FULL, 3.3)
    w, h = (W - 0.4 - 0.4) / 2, 3.75
    spots = [(0.2, 4.35), (0.2 + w + 0.4, 4.35), (0.2, 0.25), (0.2 + w + 0.4, 0.25)]
    heads = ("a slow mineral", "a coat", "nothing to grow on", "a wrong pH")
    texts = (["dolomite: +1.58,", "and still it hardly", "ever falls out"], ["the water is hungry,", "but it does not meet", "the calcite"],
             ["the water holds", "too much, and there", "is no crystal in it"], ["gas got lost on the", "way, so the index", "comes out too high"])
    for (x, y), name, text in zip(spots, heads, texts, strict=True):
        card(c, x, y, x + w, y + h, color=PALE, width=1.2)
        bold(c, x + 0.3, y + h - 0.42, name, pos="right")
        lines(c, x + 2.75, y + 2.4, text, step=0.5)
    (x, y), m = spots[0], 1.4
    drop(c, x + m, y + 1.2, 0.72)
    words(c, x + m, y + 1.15, "+1.58")
    x, y = spots[1]
    rect(c, x + 0.35, y + 0.35, x + 2.45, y + 2.7, color=WATER, fill=tint(WATER, 0.80))
    crystal(c, x + m, y + 1.35, 0.78, color="#9A3412", k=0.15, width=1.0)
    crystal(c, x + m, y + 1.35, 0.56, color=BROWN, k=0.6, layer=MARK)
    x, y = spots[2]
    rect(c, x + 0.35, y + 0.35, x + 2.45, y + 2.7, color=WATER, fill=tint(WATER, 0.80))
    for k, (dx, dy) in enumerate(((0.75, 0.8), (1.75, 0.7), (1.25, 1.45), (0.7, 2.15), (2.0, 1.4), (1.7, 2.25))):
        ball(c, x + dx, y + dy, 0.17, GREEN if k % 2 else BROWN)
    x, y = spots[3]
    c.polygon([(x + 0.75, y + 0.35), (x + 2.05, y + 0.35), (x + 2.05, y + 1.65), (x + 1.65, y + 2.05), (x + 1.65, y + 2.5), (x + 1.15, y + 2.5), (x + 1.15, y + 2.05), (x + 0.75, y + 1.65)], fill="white", color=CLAY, width=1.4, layer=FILL)
    rect(c, x + 0.79, y + 0.39, x + 2.01, y + 1.5, color=None, fill=tint(WATER, 0.6))
    way(c, (x + 1.4, y + 1.4), (x + 1.4, y + 2.95), color="#EA580C", width=1.8)
    words(c, x + 1.95, y + 2.85, "CO$_2$", color="#EA580C")


@figure("e4-11-check-will-it-fall", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table for gypsum, whose constant has the logarithm minus 4.58. Logarithm of the ion product: sea water minus 5.22, Jumping Springs minus 4.60, an invented dry bay minus 4.30.")
def fall(c):
    """E4, Chapter 11, fig:gwt-check-fall."""
    page(c, FULL, 2.1)
    card(c, 0.2, 0.2, W - 0.2, 5.1, color=PALE, width=1.2)
    bold(c, 0.6, 4.6, "gypsum", pos="right")
    words(c, 7.5, 4.6, "$\\log Q$ of the ions", pos="center")
    words(c, 11.2, 4.6, "$\\log K$ of gypsum")
    c.segment((0.5, 4.2), (W - 0.5, 4.2), color=GREY, width=0.8)
    for k, (name, q) in enumerate((("sea water", -5.22), ("water of Jumping Springs", -4.60), ("a bay that dries, invented", -4.30))):
        y = 3.55 - 1.2 * k
        drop(c, 0.95, y - 0.1, 0.24)
        words(c, 1.6, y, name, pos="right")
        words(c, 7.5, y, signed(q, "{:.2f}"))
        words(c, 11.2, y, signed(-4.58, "{:.2f}"))
        if k < 2:
            c.segment((0.5, y - 0.6), (W - 0.5, y - 0.6), color=PALE, width=0.8, layer=MARK)
