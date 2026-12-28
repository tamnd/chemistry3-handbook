"""B3, Chapter 12, fig:pcr-error. Two copiers: one for the whole book, and one for a single page that also copies its copies."""

from _b3 import EDGE, RIGHT, WRONG, cross, hook, tint
from _b3_01 import panel, words
from _b3_12 import page
from chb.figlib import FULL, figure


def sheet(c, x, y, ink, s=0.42):
    c.polygon([(x, y), (x + s, y), (x + s, y + 1.35 * s), (x, y + 1.35 * s)], fill=tint(ink, 0.75), color=ink, width=0.8)
    for k in range(3):
        c.segment((x + 0.2 * s, y + (0.4 + 0.28 * k) * s), (x + 0.8 * s, y + (0.4 + 0.28 * k) * s), color=ink, width=0.6)


def book(c, x, y):
    for k in range(5):
        sheet(c, x + 0.1 * k, y + 0.07 * k, WRONG if k == 2 else "#64748B", 0.62)


@figure("b3-12-error-copies-everything", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Two panels. On the left, with a red cross, a book of many pages becomes three whole books. On the right, with a green hook, one red page of a book becomes two pages, then four, then eight, while the book stays as it is.")
def error(c):
    page(c, FULL, 2.6)
    panel(c, 0.1, 0.1, 5.4, 6.5, WRONG, 0.96)
    panel(c, 5.6, 0.1, 13.5, 6.5, RIGHT, 0.96)
    words(c, 2.95, 6.05, "copies the whole book")
    words(c, 9.75, 6.05, "copies one page, and its copies")
    cross(c, 0.55, 6.05)
    hook(c, 6.05, 6.05)
    book(c, 0.6, 3.0)
    c.arrow((1.95, 3.55), (3.0, 3.55), color=EDGE, width=1.2)
    for k in range(3):
        book(c, 3.5, 4.2 - 1.55 * k)
    book(c, 5.95, 3.0)
    words(c, 6.5, 2.5, "stays")
    x = (7.9, 9.15, 10.4, 11.65)
    for n in range(4):
        for k in range(2**n):
            m = 2**n if n < 3 else 4
            sheet(c, x[n] + (0.62 * (k // 4) if n == 3 else 0), 3.35 + 0.95 * ((k % m) - (m - 1) / 2), WRONG)
        words(c, x[n] + (0.52 if n == 3 else 0.21), 0.75, str(2**n))
        if n:
            c.arrow((x[n] - 0.72, 3.6), (x[n] - 0.12, 3.6), color=EDGE, width=1.0)
