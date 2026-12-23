"""S13, Chapter 7, fig:roo-s-is-a-ball. The clouds 1s and 2s of hydrogen, cut open, in one scale."""

from _s13_07 import A0, cut, field, page, ruler, speckle, spot

from chb.figlib import FULL, figure

HALF = 0.52                       # nm, half the width of a frame
ONE, TWO = cut(1, 0, 0, 900, 0.3, seed=2), cut(2, 0, 0, 1700, HALF, seed=3)
GAP = 2 * A0                      # here the function 2s is zero
assert round(GAP, 2) == 0.11


@figure("s13-07-s-is-a-ball", size=(FULL, 2.55), kind="orbital", aspect="equal",
        alt="Two round clouds of dots, cut open through the nucleus, in one scale. 1s is small and thick in the middle. 2s has a small "
            "thick middle, then a thin ring with no dots, and around it a wide thin cloud.")
def balls(c):
    page(c, FULL, 2.55)
    s, w = 5.6, 5.8
    for k, (dots, name) in enumerate(((ONE, "1"), (TWO, "2"))):
        x = 0.1 + 7.4 * k
        field(c, x, 0.62, w, w)
        speckle(c, ((x + w / 2 + s * a, 0.62 + w / 2 + s * b) for a, b in dots if max(abs(a), abs(b)) < 0.505), size=1.1)
        spot(c, x + w / 2, 0.62 + w / 2, 0.05)
        c.label((x + 0.45, 6.0), rf"{name}\mathrm{{s}}", pos="center")
        ruler(c, x + 5.0, 1.15, s, 0.2)
    p = 7.5 + w / 2 + s * GAP * 0.71, 0.62 + w / 2 + s * GAP * 0.71
    q = p[0] + 0.95, 5.85
    c.segment(p, q, color="ink", width=0.6, layer=4)
    c.path([(q[0] - 1.05, q[1]), (q[0] + 1.05, q[1]), (q[0] + 1.05, 6.36), (q[0] - 1.05, 6.36)], closed=True, color=None, fill="#F8FAFC", layer=3)
    c.text(q, "no dots here", pos="above", gap=2, size="footnotesize")
    c.text((0.1 + w / 2, 0.25), "energy step 1", pos="center")
    c.text((7.5 + w / 2, 0.25), "energy step 2", pos="center")
