"""B3, Chapter 14, fig:cpr-body-or-germ. Who has the new text afterwards: one person, or a part of every later generation. An invented family."""

from _b3 import EDGE, GREY, note, page, tint
from _b3_01 import panel, words
from chb.figlib import FULL, figure

ORANGE = "#B45309"


def person(c, x, y, mark="", s=1.0):
    """A person as a head and a body. mark is "" (old text), "some" (the text is new in some cells) or "all"."""
    fill = tint(ORANGE, 0.35) if mark == "all" else "white"
    c.path([(x - 0.3 * s, y - 0.62 * s), (x - 0.27 * s, y - 0.1 * s), (x + 0.27 * s, y - 0.1 * s), (x + 0.3 * s, y - 0.62 * s)], color=EDGE, width=1.2, closed=True, fill=fill)
    c.circle((x, y + 0.13 * s), 0.21 * s, fill=fill, color=EDGE, width=1.2)
    if mark == "some":
        for u, v in ((-0.08, -0.3), (0.1, -0.42), (0.02, -0.2)):
            c.circle((x + u * s, y + v * s), 0.05, fill=ORANGE, color=ORANGE)


def tree(c, x0, marks):
    """Three generations: a couple, three children (the middle one with a partner), three grandchildren."""
    top, mid, low = 4.65, 2.95, 1.25
    a, b = x0 + 2.6, x0 + 3.9
    kids = [x0 + 0.9, x0 + 2.4, x0 + 3.9]
    c.segment((a + 0.32, top - 0.1), (b - 0.32, top - 0.1), color=GREY, width=1.1)
    c.segment((x0 + 3.25, top - 0.1), (x0 + 3.25, top - 0.95), color=GREY, width=1.1)
    c.segment((kids[0], top - 0.95), (kids[2], top - 0.95), color=GREY, width=1.1)
    for k in kids:
        c.segment((k, top - 0.95), (k, mid + 0.38), color=GREY, width=1.1)
    mate = x0 + 5.2
    c.segment((kids[2] + 0.32, mid - 0.1), (mate - 0.32, mid - 0.1), color=GREY, width=1.1)
    c.segment((x0 + 4.55, mid - 0.1), (x0 + 4.55, mid - 0.95), color=GREY, width=1.1)
    grand = [x0 + 3.25, x0 + 4.55, x0 + 5.85]
    c.segment((grand[0], mid - 0.95), (grand[2], mid - 0.95), color=GREY, width=1.1)
    for k in grand:
        c.segment((k, mid - 0.95), (k, low + 0.38), color=GREY, width=1.1)
    for name, x, y in (("a", a, top), ("b", b, top), ("k0", kids[0], mid), ("k1", kids[1], mid), ("k2", kids[2], mid), ("m", mate, mid), ("g0", grand[0], low), ("g1", grand[1], low), ("g2", grand[2], low)):
        person(c, x, y, marks.get(name, ""))


@figure("b3-14-body-cell-or-germ-line", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two family trees with three generations. Left, only one person of the first generation has orange dots, and all children and grandchildren are white. Right, one person of the first generation is orange, and so are two of the three children and one of the three grandchildren.")
def body_or_germ(c):
    page(c, FULL, 2.6)
    for x0, head, marks in ((0.08, "a body cell was changed", {"a": "some"}), (6.8, "the germ line was changed", {"a": "all", "k0": "all", "k2": "all", "g1": "all"})):
        panel(c, x0, 0.1, x0 + 6.55, 6.5, GREY, 0.97)
        words(c, x0 + 3.27, 6.12, head, colour=ORANGE)
        tree(c, x0 + 0.05, marks)
    note(c, 6.5, 0.4, "dots: some cells")
    note(c, 13.2, 0.4, "full: every cell")
