"""S13, Chapter 1, fig:ray-lighter. A balance: 40 rows of 46 electrons, which is 1840, against one hydrogen atom (1837)."""

from _s13_01 import ELECTRON, WIDE, figure, page, tint


@figure("s13-01-lighter-than-the-lightest", size=(WIDE, 2.35), kind="drawing",
        alt="A balance with two pans at the same height. On the left pan lies a block of 40 rows with 46 small blue dots, about 1840 "
            "electrons. On the right pan lies one ball, a hydrogen atom.")
def balance(c):
    page(c, WIDE, 2.35)
    x, y = 5.4, 4.55
    c.segment((x, 0.5), (x, y), color="ink", width=2.0)
    c.path([(x - 1.0, 0.4), (x + 1.0, 0.4), (x + 0.5, 0.65), (x - 0.5, 0.65)], closed=True, color="ink", width=0.8, fill=tint("ink", 0.7))
    c.segment((x - 3.1, y), (x + 3.1, y), color="ink", width=2.0)
    c.circle((x, y), 0.12, color="ink", fill="white", width=1.0)
    for s in (-1, 1):
        p = x + 3.1 * s
        for t in (-1.6, 1.6):
            c.segment((p, y), (p + t, 1.45), color="muted", width=0.6)
        c.rounded_rect(p - 1.75, 1.3, p + 1.75, 1.45, 0.05, color="ink", width=0.8, fill=tint("ink", 0.7))
    d = 0.05
    c.points([(x - 3.1 + d * (i - 22.5), 1.52 + d * j) for i in range(46) for j in range(40)], color=ELECTRON, r=0.42)
    c.circle((x + 3.1, 1.95), 0.5, color="ink", width=0.9, fill=tint("#6B7280", 0.75))
    c.label((x + 3.1, 1.95), r"\mathrm{H}", pos="center")
    c.text((x - 3.1, 1.15), "about 1840 electrons", pos="below", gap=2)
    c.text((x + 3.1, 1.15), "1 atom of hydrogen", pos="below", gap=2)
