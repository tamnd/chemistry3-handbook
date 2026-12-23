"""P3, Chapter 9, fig:ice-check-forms. A table with gaps on four forms."""

from _p3_09 import STOCK, page, rect, words

from chb.figlib import WIDE, figure

ROWS = (("A", "yes", "no", ""), ("B", "no", "", "yes"), ("C", "", "yes", "no"), ("D", "yes", "no", "yes"))


@figure("p3-09-check-forms", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A table with the columns: in its own field, a lower form exists, changed after a year. Row A: yes, no, gap. Row B: no, gap, yes. Row C: gap, yes, no. Row D: yes, no, yes.")
def table(c):
    page(c, WIDE, 2.4)
    xs = (2.9, 5.9, 9.0)
    for x, a, b in zip(xs, ("in its own", "a lower form", "changed"), ("field?", "exists?", "after a year?")):
        words(c, x, 5.65, a, size="small")
        words(c, x, 5.2, b, size="small")
    c.segment((0.2, 4.85), (10.6, 4.85), color="ink", width=1.0)
    for k, (name, *cells) in enumerate(ROWS):
        y = 4.25 - 1.12 * k
        words(c, 0.75, y, name, size="normalsize")
        for x, t in zip(xs, cells):
            if t:
                words(c, x, y, t)
            else:
                rect(c, x - 0.75, y - 0.32, x + 0.75, y + 0.32, "white", "ink", 0.9)
        c.segment((0.2, y - 0.56), (10.6, y - 0.56), color=STOCK, width=0.4)
