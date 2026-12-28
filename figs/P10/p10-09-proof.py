"""P10, Chapter 9, Page 9.4 and the page of errors: one atom in three molecules, a mark that falls off, small and large pools, two stories, a flag."""

from _p10_fol import BELL, FILL, FULL, GREY, INK, MARK, PALE, SILENT, WARM, WATER, Plot, atom, figure, flag, np, page, pools, ring, tint, way, words


def molecule(c, x, y, r, sides, first, hit):
    """A polygon with an atom in each corner, one of them marked."""
    for k, (u, v) in enumerate(ring(c, x, y, r, sides=sides, first=first)):
        atom(c, u, v, 0.14, marked=k == hit)


@figure("p10-09-atom-or-molecule", size=(FULL, 1.9), aspect="auto", kind="mechanism", alt="Three different molecules in a row, drawn as a ring of six, a ring of five and a square, with arrows between them. The same marked atom sits in each. Below each one stands: click.")
def three_molecules(c):
    """P10, Chapter 9, fig:fol-atom-or-molecule."""
    page(c, FULL, 1.9)
    for x, sides, first, hit, name in ((2.2, 6, 0.0, 1, "first molecule"), (6.7, 5, np.pi / 2, 4, "second molecule"), (11.2, 4, np.pi / 4, 1, "third molecule")):
        molecule(c, x, 2.7, 0.85, sides, first, hit)
        words(c, x, 4.35, name)
        words(c, x, 1.15, "click", color=BELL)
    way(c, (3.7, 2.7), (5.2, 2.7))
    way(c, (8.2, 2.7), (9.7, 2.7))
    words(c, 6.7, 0.45, "The counter hears the same thing three times.", color=GREY)


def ethanol(c, x, y, heavy):
    """Ethanol with one D: `heavy` is "O" or "C"."""
    at = {"C1": (x, y), "C2": (x + 0.95, y), "O": (x + 1.9, y), "H1": (x - 0.85, y), "H2": (x, y + 0.8), "H3": (x, y - 0.8), "H4": (x + 0.95, y + 0.8), "H5": (x + 0.95, y - 0.8), "H6": (x + 2.7, y)}
    for a, b in (("C1", "C2"), ("C2", "O"), ("C1", "H1"), ("C1", "H2"), ("C1", "H3"), ("C2", "H4"), ("C2", "H5"), ("O", "H6")):
        c.segment(at[a], at[b], color=INK, width=1.4, layer=FILL)
    for k, (u, v) in at.items():
        d = {"O": "H6", "C": "H4"}.get(heavy) == k
        c.circle((u, v), 0.24, color=SILENT if d else None, fill=tint(SILENT, 0.75) if d else "white", width=1.1, layer=MARK)
        words(c, u, v, "\\textbf{D}" if d else k[0], color=SILENT if d else INK)


@figure("p10-09-mark-that-falls-off", size=(FULL, 2.7), aspect="auto", kind="structure", alt="Two rows. In the upper row ethanol has its D on the oxygen atom. After less than a second in water the ethanol has only common hydrogen and the D is in the water. In the lower row the D sits on a carbon atom, and after the same time it is still there.")
def falls_off(c):
    """P10, Chapter 9, fig:fol-falls-off."""
    page(c, FULL, 2.7)
    for y, where, after in ((5.2, "O", "H"), (1.75, "C", "C")):
        ethanol(c, 1.2, y, where)
        way(c, (4.6, y), (6.2, y), color=WATER)
        words(c, 5.4, y + 0.35, "in water", color=WATER)
        ethanol(c, 7.6, y, after)
    words(c, 5.4, 4.8, "less than", color=GREY)
    words(c, 5.4, 4.38, "a second", color=GREY)
    c.circle((12.2, 5.2), 0.85, color=WATER, fill=tint(WATER, 0.88), width=1.1, layer=FILL)
    c.path([(11.75, 5.0), (12.2, 5.4), (12.65, 5.0)], color=INK, width=1.4, layer=FILL)
    for u, v, s in ((11.75, 5.0, "H"), (12.2, 5.4, "O"), (12.65, 5.0, "D")):
        c.circle((u, v), 0.22, color=SILENT if s == "D" else None, fill=tint(SILENT, 0.75) if s == "D" else tint(WATER, 0.88), width=1.0, layer=MARK)
        words(c, u, v, "\\textbf{D}" if s == "D" else s, color=SILENT if s == "D" else INK)
    words(c, 12.2, 3.95, "in the water")
    c.segment((0.3, 3.5), (13.1, 3.5), color=PALE, width=0.8)
    words(c, 12.2, 1.95, "still in", color=INK)
    words(c, 12.2, 1.53, "the ethanol", color=INK)


@figure("p10-09-small-pool-large-pool", size=(FULL, 2.7), aspect="auto", kind="drawing", alt="On the left a source sends the same stream into a small and a large pool. After five minutes the small pool is almost all blue, the large one a little more than half. On the right two curves over 20 minutes: the small pool comes to 100 percent in about five minutes, the large one is still at 96 percent after 20.")
def small_large(c):
    """P10, Chapter 9, fig:fol-small-large."""
    page(c, FULL, 2.7)
    t0 = 5.0
    small, large = float(pools.fill(t0, 1.0)), float(pools.fill(t0, 6.0))
    c.rounded_rect(0.2, 3.0, 1.3, 4.1, 0.15, color=BELL, fill=tint(BELL, 0.55), width=1.2, layer=FILL)
    words(c, 0.75, 2.65, "source")
    for x0, y0, side, share, top in ((3.2, 5.0, 0.8, small, 5.4), (2.65, 1.3, 1.96, large, 2.28)):
        c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], fill="white", color=None, layer=FILL)
        c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + share * side), (x0, y0 + share * side)], fill=tint(BELL, 0.55), color=None, layer=FILL)
        c.polygon([(x0, y0), (x0 + side, y0), (x0 + side, y0 + side), (x0, y0 + side)], color=INK, width=1.4, layer=MARK)
        way(c, (1.4, 3.8 if top > 4 else 3.3), (x0 - 0.12, top), color=BELL)
        way(c, (x0 + side + 0.1, top), (x0 + side + 0.75, top), color=GREY)
    words(c, 3.6, 6.2, "10 units")
    words(c, 3.63, 0.9, "60 units")
    words(c, 3.63, 0.4, "after 5 minutes", color=GREY)
    p = Plot(c, (7.2, 1.05, 11.9, 5.85), (0, 20), (0, 100))
    p.axes((0, 5, 10, 15, 20), (0, 25, 50, 75, 100), "time, min", "marked share, percent")
    p.upright(t0)
    p.curve(lambda t: 100 * (1 - np.exp(-t)), color=WARM, width=1.9)
    p.curve(lambda t: 100 * (1 - np.exp(-t / 6)), color=BELL, width=1.9)
    p.dots([t0], [100 * small], r=2.2, color=WARM, hollow=True)
    p.dots([t0], [100 * large], r=2.2, color=BELL, hollow=True)
    p.text(12.5, 90.5 - 13.5, "large", color=BELL, pos="right")
    words(c, 12.0, p.at(0, 100)[1], "small", pos="right", color=WARM)
    p.text(19.5, 6, "model", color=GREY, pos="left")


@figure("p10-09-two-stories-one-curve", size=(FULL, 3.1), aspect="auto", kind="graph", alt="Two columns. Left: an arrow from A to B, and below it two rising curves, where B starts flat. Right: arrows from X to A and from X to a larger pool B, and below it two rising curves of nearly the same form, where B starts with a slope.")
def two_stories(c):
    """P10, Chapter 9, fig:fol-two-stories."""
    page(c, FULL, 3.1)
    ta, tb = 3.0, 6.0
    left = (lambda t: 100 * (1 - np.exp(-t / ta)), lambda t: 100 * (1 - (tb * np.exp(-t / tb) - ta * np.exp(-t / ta)) / (tb - ta)))
    right = (left[0], lambda t: 100 * (1 - np.exp(-t / 9.5)))

    def pool(x, y, r, name, col):
        c.circle((x, y), r, color=col, fill=tint(col, 0.85), width=1.4, layer=FILL)
        words(c, x, y, "\\textit{" + name + "}", color=col)

    y = 6.75
    way(c, (0.7, y), (1.75, y), color=GREY)
    pool(2.25, y, 0.4, "A", WARM)
    way(c, (2.75, y), (3.8, y))
    pool(4.3, y, 0.4, "B", BELL)
    pool(8.6, y, 0.35, "X", GREY)
    way(c, (9.05, y + 0.12), (10.5, y + 0.52))
    way(c, (9.05, y - 0.12), (10.35, y - 0.4))
    pool(10.95, y + 0.6, 0.34, "A", WARM)
    pool(10.95, y - 0.5, 0.52, "B", BELL)
    for x0, pair in ((1.1, left), (7.9, right)):
        p = Plot(c, (x0, 1.05, x0 + 4.6, 5.0), (0, 10), (0, 100))
        p.axes((0, 5, 10), (0, 50, 100), "time, min", "marked share, percent")
        for f, col, name in zip(pair, (WARM, BELL), "AB", strict=True):
            p.curve(f, color=col, width=1.9)
            words(c, x0 + 4.75, p.at(0, float(f(10.0)))[1], "\\textit{" + name + "}", pos="right", color=col)
    words(c, 5.75, 1.45, "model", pos="left", color=GREY)
    words(c, 12.55, 1.45, "model", pos="left", color=GREY)


@figure("p10-09-error-mark-is-the-molecule", size=(FULL, 2.6), aspect="auto", kind="drawing", alt="Two rows. In the upper row the same six-cornered molecule stands three times, each time with its flag. In the lower row a six-cornered, a five-cornered and a four-cornered molecule stand one after the other, and the same flag is on each of them.")
def error(c):
    """P10, Chapter 9, fig:fol-error."""
    page(c, FULL, 2.6)
    for y, shapes, name, col in ((4.6, (6, 6, 6), ("the wrong", "picture"), "#B91C1C"), (1.4, (6, 5, 4), ("the better", "one"), "#15803D")):
        words(c, 0.2, y + 0.25, name[0], pos="right", color=col)
        words(c, 0.2, y - 0.2, name[1], pos="right", color=col)
        for k, sides in enumerate(shapes):
            x = 4.0 + 3.6 * k
            first = {6: 0.0, 5: np.pi / 2, 4: np.pi / 4}[sides]
            ring(c, x, y, 0.7, sides=sides, first=first, fill=tint({6: WARM, 5: SILENT, 4: BELL}[sides], 0.85))
            high = {6: 0.7 * np.sin(np.pi / 3), 5: 0.7, 4: 0.7 * np.sin(np.pi / 4)}[sides]
            flag(c, x, y + high, 0.5)
            if k < 2:
                way(c, (x + 1.15, y), (x + 2.45, y), color=GREY)
    c.segment((0.2, 3.15), (13.2, 3.15), color=PALE, width=0.8)
