"""E4, Chapter 11, Section 6: what a rock gives to the water, and how arsenic lets go when the rust under it dissolves."""

from _e4_gwt import (
    BACK,
    CLAY,
    FULL,
    GREY,
    INK,
    LEAF,
    MARK,
    MELT,
    PALE,
    WATER,
    W,
    ball,
    blob,
    bold,
    figure,
    lines,
    math,
    page,
    rect,
    tint,
    way,
    words,
)

RUST, SAND, ARSENIC = "#9A3412", "#D9C08A", "#7C3AED"
TABLE = [
    ("iron", RUST, ["rust on the grains,", "dark minerals"], ["no oxygen in the water"]),
    ("fluoride", CLAY, ["fluorite, apatite, some", "micas, volcanic glass"], ["little calcium, high pH,", "much time"]),
    ("arsenic", ARSENIC, ["on the skin of rust,", "in pyrite"], ["the rust dissolves,", "or the pH is high,", "or air gets to pyrite"]),
]


@figure("e4-11-what-the-rock-gives", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table. Iron sits in rust and dark minerals and goes into water without oxygen. Fluoride sits in fluorite, apatite, some micas and volcanic glass and goes into water with little calcium, a high pH and much time. Arsenic sits on the skin of rust and in pyrite and goes into the water when the rust dissolves, when the pH is high, or when air gets to pyrite.")
def rock_gives(c):
    """E4, Chapter 11, fig:gwt-rock-gives."""
    page(c, FULL, 2.35)
    a, b = 3.0, 8.2
    bold(c, a, 5.6, "where it sits", pos="right")
    bold(c, b, 5.6, "what lets it go", pos="right")
    c.segment((0.2, 5.2), (W - 0.2, 5.2), color=GREY, width=1.0)
    y = 4.8
    for name, color, sits, goes in TABLE:
        n = max(len(sits), len(goes))
        rect(c, 0.3, y - 0.5 * (n - 1) - 0.2, 0.5, y + 0.2, color=color, fill=color)
        bold(c, 0.75, y, name, pos="right", color=color)
        lines(c, a, y, sits, step=0.5)
        lines(c, b, y, goes, step=0.5)
        y -= 0.5 * n
        if name != "arsenic":
            c.segment((0.2, y), (W - 0.2, y), color=PALE, width=0.8)
        y -= 0.45


@figure("e4-11-iron-lets-arsenic-go", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two grains of sand in water. Left, with oxygen: the grain has a whole skin of rust, and arsenic sits on the skin. Right, without oxygen and beside old plant matter: only pieces of the skin are left, and iron ions and arsenic drift in the water.")
def lets_go(c):
    """E4, Chapter 11, fig:gwt-iron-arsenic."""
    page(c, FULL, 3.0)
    w = 6.4
    for k, x in enumerate((0.2, W - 0.2 - w)):
        rect(c, x, 1.75, x + w, 7.25, color=WATER, fill=tint(WATER, 0.85 if k == 0 else 0.78), width=1.0, layer=BACK)
        m, n, r = x + (3.0 if k == 0 else 2.55), 4.2, 1.45
        core = blob(m, n, r, 5, n=16, rough=0.05)
        if k == 0:
            c.polygon(blob(m, n, r + 0.3, 5, n=16, rough=0.05), fill=tint(RUST, 0.25), color=RUST, width=1.0)
        c.polygon(core, fill=SAND, color=INK, width=1.0)
        if k:
            for i in (2, 3, 9):
                p, q = core[i], core[i + 1]
                out = lambda u: (m + (u[0] - m) * 1.17, n + (u[1] - n) * 1.17)  # noqa: E731, B023
                c.polygon([p, q, out(q), out(p)], fill=tint(RUST, 0.25), color=RUST, width=0.8)
        words(c, m, n, "grain of sand")
        if k == 0:
            for deg in (12, 55, 98, 141, 200, 250, 300, 340):
                t = math.radians(deg)
                ball(c, m + 1.95 * math.cos(t), n + 1.95 * math.sin(t), 0.27, ARSENIC, "As", k=0.78, layer=MARK, size="footnotesize")
            for u, v in ((0.75, 6.7), (5.7, 6.55), (5.75, 2.35), (0.7, 2.3)):
                ball(c, x + u, v, 0.32, MELT, "O$_2$", k=0.85, size="footnotesize")
        else:
            for u, v in ((0.6, 6.35), (2.7, 6.75), (4.75, 5.15), (0.55, 2.6), (3.2, 2.2)):
                ball(c, x + u, v, 0.27, ARSENIC, "As", k=0.78, layer=MARK, size="footnotesize")
            for u, v in ((1.55, 6.65), (4.6, 6.6), (4.65, 3.75), (1.6, 2.2)):
                ball(c, x + u, v, 0.42, RUST, "Fe$^{2+}$", k=0.82, layer=MARK, size="footnotesize")
            c.polygon([(x + 5.35, 1.9), (x + 5.6, 7.1), (x + 6.15, 7.1), (x + 6.05, 5.4), (x + 6.2, 3.8), (x + 6.0, 1.9)], fill=tint("#4A3322", 0.35), color="#4A3322", width=1.0)
            c.segment((x + 5.68, 2.1), (x + 5.88, 6.9), color="#4A3322", width=0.7, layer=MARK)
            words(c, x + 5.25, 2.65, "wood", pos="left")
    bold(c, 0.2 + w / 2, 1.25, "with oxygen")
    words(c, 0.2 + w / 2, 0.7, "the skin of rust holds the arsenic")
    bold(c, W - 0.2 - w / 2, 1.25, "without oxygen, with old plants")
    words(c, W - 0.2 - w / 2, 0.7, "the rust dissolves and lets it go")
