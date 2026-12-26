"""O2, Chapter 14, fig:ser-sanger. From a hormone in a bottle to a map: four stations. The years: refs/wikipediasanger2026.yaml."""

from _o2_14 import CENTRE, NOTE, goes, np, page, panel, unit, words

from chb.figlib import FULL, figure

H = 2.35
X = (1.72, 5.06, 8.4, 11.74)


@figure("o2-14-sanger-1955", size=(FULL, H), aspect="auto", kind="story",
        alt="Four fields in a row. First: a small bottle with powder and a question mark. Second: short pieces of a chain on paper, and the first unit of one piece has a yellow mark. "
            "Third: pieces laid over each other so that equal letters stand in one column. Fourth: two rows of units with two bridges, the map. Under the fields stand years: before "
            "1945, 1951 and 1952 for the two chains, 1955 for the bridges, 1958 for the Nobel Prize.")
def story(c):
    page(c, FULL, H)
    for x in X:
        panel(c, x - 1.45, 1.35, x + 1.45, 5.85, k=0.97)
    for x in X[:3]:
        goes(c, (x + 1.5, 3.6), (x + 1.85, 3.6), width=1.2)
    x = X[0]
    c.polygon([(x - 0.6, 2.0), (x + 0.6, 2.0), (x + 0.6, 3.7), (x + 0.32, 4.05), (x + 0.32, 4.45), (x - 0.32, 4.45), (x - 0.32, 4.05), (x - 0.6, 3.7)], fill="white", color="ink", width=1.1)
    c.polygon([(x - 0.57, 2.03), (x + 0.57, 2.03), (x + 0.57, 2.65), (x + 0.1, 2.85), (x - 0.57, 2.6)], fill="#E5E7EB", color="muted", width=0.6)
    c.rounded_rect(x - 0.4, 4.45, x + 0.4, 4.75, 0.05, fill=NOTE, color="ink", width=0.8)
    words(c, x, 3.4, "insulin")
    words(c, x, 5.3, "one order?")
    x = X[1]
    words(c, x, 5.3, "a mark, then pieces")
    for t, px, py, mk in (("FVN", x - 0.9, 4.4, True), ("SHL", x + 0.3, 3.75, False), ("VEA", x - 0.95, 3.1, False), ("FVNQ", x - 0.55, 2.3, True)):
        row(c, t, px, py, mk)
    x = X[2]
    words(c, x, 5.3, "equal ends")
    for k, (t, shift) in enumerate((("FVN", 0), ("VNQ", 1), ("NQH", 2))):
        row(c, t, x - 0.88 + 0.44 * shift, 4.35 - 0.6 * k, k == 0)
    goes(c, (x, 2.85), (x, 2.45), CENTRE)
    row(c, "FVNQH", x - 0.88, 2.0, True)
    x = X[3]
    words(c, x, 5.3, "a map")
    u = np.linspace(x - 1.2, x + 1.2, 10)
    c.path([(u[2], 3.9), (u[2], 2.9)], color=NOTE, width=2)
    c.path([(u[6], 3.9), (u[6], 2.9)], color=NOTE, width=2)
    for y, n in ((3.9, 8), (2.9, 10)):
        c.path([(u[0], y), (u[n - 1], y)], color="muted", width=1.0)
        for k in range(n):
            c.circle((u[k], y), 0.115, n=30, color=CENTRE, fill="white" if k not in (2, 6) else NOTE, width=0.9)
    for x, rows in zip(X, (("a bottle from", "the chemist's"), ("1951: long chain", "1952: short chain"), ("1955: the", "bridges, too"), ("1958:", "Nobel Prize")), strict=True):
        words(c, x, 0.95, rows[0])
        words(c, x, 0.5, rows[1])


def row(c, letters, x, y, marked=False):
    for k, t in enumerate(letters):
        if k == 0 and marked:
            c.circle((x, y), 0.28, n=48, color=None, fill="#FACC15")
        unit(c, x + 0.44 * k, y, t, CENTRE)
