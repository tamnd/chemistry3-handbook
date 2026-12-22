"""P1, Chapter 6, fig:orb-numbers-to-names. From the level 4 to its sixteen orbitals: n, then l, then m."""

from _p1_06 import page

from chb.figlib import FULL, figure, tint

COLOUR = ("#6B7280", "#1D4ED8", "#0F6868", "#B3471B")


@figure("p1-06-numbers-to-names", size=(FULL, 1.95), kind="drawing",
        alt="A tree. At the top n = 4. Below it four branches, l = 0, 1, 2 and 3, with the names 4s, 4p, 4d and 4f. Below "
            "them the values of m: 0 for 4s, from -1 to 1 for 4p, from -2 to 2 for 4d and from -3 to 3 for 4f, which makes "
            "sixteen boxes.")
def names(c):
    page(c, 13.46, 4.95)
    side, x, top, boxes = 0.68, 0.95, (6.9, 4.6), 0
    for l in range(4):
        wide = side * (2 * l + 1)
        mid = x + wide / 2
        c.segment((top[0], top[1] - 0.25), (mid, 3.25), color="ink", width=0.8)
        c.label((mid, 2.95), f"\\ell = {l}", pos="center", gap=0)
        for k in range(2 * l + 1):
            a = x + side * k
            c.polygon([(a, 1.25), (a + side, 1.25), (a + side, 1.95), (a, 1.95)], fill=tint(COLOUR[l], 0.8), color=COLOUR[l], width=0.9)
            c.label((a + side / 2, 1.6), f"{k - l}", pos="center", gap=0, size="footnotesize")
            boxes += 1
        c.segment((mid, 2.68), (mid, 1.97), color="ink", width=0.8)
        c.text((mid, 0.8), f"4{'spdf'[l]}", pos="center", gap=0, color=COLOUR[l])
        c.text((mid, 0.25), ("1 orbital", "3 orbitals", "5 orbitals", "7 orbitals")[l], pos="center", gap=0, size="footnotesize")
        x += wide + 0.45
    assert boxes == 16
    c.label(top, "n = 4", pos="center", gap=0)
    c.label((0.15, 1.6), "m_\\ell", pos="right", gap=0)
