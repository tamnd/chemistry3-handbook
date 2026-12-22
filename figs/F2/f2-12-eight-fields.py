"""F2, Chapter 12, fig:nbk-eight-fields. The empty page."""

from _f2_12 import FIELDS, OK, page, said

from chb.figlib import WIDE, figure

HIGH = 6.6
ROW = [1, 1, 1.4, 1, 2.6, 1.8, 1.8, 1.4]      # the height of a field, as a part


@figure("f2-12-eight-fields", size=(WIDE, HIGH / 2.54), kind="drawing",
        alt="An empty page with eight fields, one below the other. " + " ".join(f"{n}: {q}" for _, n, q in FIELDS))
def eight_fields(c):
    c.view(0, 10.8, 0, HIGH)
    x0, x1, y1, y0 = 0.05, 10.7, HIGH - 0.05, 0.12
    page(c, x0, y0, x1, y1, step=99, margin=2.6)
    y, unit = y1, (y1 - y0) / sum(ROW)
    for (_, name, ask), k in zip(FIELDS, ROW, strict=True):
        c.text((x0 + 0.2, y - 0.27), r"\strut\textbf{" + name + "}", pos="right", gap=0, size="footnotesize", color=OK)
        said(c, x0 + 2.8, y - 0.27, ask)
        y -= k * unit
        if y > y0 + 0.01:
            c.segment((x0, y), (x1, y), width=0.8)
