"""A1, Chapter 14, fig:qua-cover. The chart of the kilogram at the end of four years, with the future covered."""

from _a1_14 import ANALYTE, GREY, LIMIT, kilogram, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS, S = kilogram()


@figure("a1-14-cover-the-years", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The same chart four times. At the end of 1984 the right part is grey. At the end of 1985 there are fifteen new points. At the end of 1986 there are 64 more, most of them above the middle, one above the limit. "
            "At the end of 1987 nearly all new points lie above the middle.")
def cover(c):
    page(c, FULL, 2.9)
    for k, end in enumerate((1985, 1986, 1987, 1988)):
        x, y = 0.15 + 6.7 * (k % 2), 3.95 - 3.6 * (k // 2)
        f = ph.Frame(c, (1981.8, 1988.6), (-0.12, 0.14), box=(x, y, x + 6.45, y + 2.7))
        a, b = f(end, -0.12), f(1988.6, 0.14)
        c.polygon([(x, y), (x + 6.45, y), (x + 6.45, y + 2.7), (x, y + 2.7)], fill="#FBFCFD", color="light", width=0.6)
        for m in (-3, 0, 3):
            c.segment(f(1981.8, m * S), f(1988.6, m * S), color=LIMIT if m else "ink", width=1.0 if m else 0.7)
        c.polygon([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], fill=tint(GREY, 0.55), color=GREY, width=0.7)
        if k < 3 or end < 1988.6:
            words(c, ((a[0] + b[0]) / 2, y + 1.35), "?", size="Large")
        for t, v in ROWS:
            if 1981.8 < t < end:
                out = t > 1985 and abs(v) > 3 * S
                c.circle(f(t, v), 0.055, n=14, fill=LIMIT if out else ANALYTE, color=None)
                if out:
                    c.circle(f(t, v), 0.13, n=24, color=LIMIT, width=1.0)
        words(c, (x + 0.1, y + 2.95), f"at the end of {end - 1}", pos="right")
