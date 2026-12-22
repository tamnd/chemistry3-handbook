"""P1, Chapter 12, fig:mag-three-views-oxygen. Oxygen in three views: the liquid at the magnet, one molecule, the symbols."""

from _p1_12 import DOWN, OXYGEN, UP, ladder, molecule_levels, order, p_dots, poles

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p1-12-three-views-oxygen", size=(FULL, 2.3), kind="three-views",
        alt="Three pictures. Pale blue liquid oxygen hangs between the two poles of a magnet. One molecule: four lobes of dots "
            "round two nuclei, the shape of a pi star orbital, and two arrows that point up. The symbols: the level diagram with "
            "six electrons below and two single ones above, and the bond order, six minus two over two, is two.")
def three_views(c):
    c.fixed = 1.0
    for x, words in ((0, "what you see"), (4.65, "what one molecule does"), (9.15, "what the symbols say")):
        c.text((x, 2.45), words)
    poles(c, 0, 0.35, gap=1.1, length=1.2)
    top = [(-0.55 + 1.1 * k / 20, 0.36 - 0.2 * (1 - (k / 10 - 1) ** 2)) for k in range(21)]
    low = [(0.55 - 1.1 * k / 20, -0.36 - 0.12 * (1 - (k / 10 - 1) ** 2)) for k in range(21)]
    c.path([(a, b + 0.35) for a, b in top + low], closed=True, fill=OXYGEN, color="ink", width=0.7)
    c.text((0, -1.75), "the liquid stays")
    s = 0.0112
    for x, y, w in p_dots(120.752, False, -1, 800):
        if abs(x) < 150 and abs(y) < 140:
            c.circle((4.65 + s * x, 0.35 + s * y), 0.02, n=8, fill=DOWN if w > 0 else UP, color=None)
    for q in (-1, 1):
        c.circle((4.65 + q * s * 60.4, 0.35), 0.07, fill="ink", color="white", width=0.6)
        c.arrow((6.5 + 0.14 * q, 0.0), (6.5 + 0.14 * q, 0.75), color="ink", width=1.3)
    c.text((4.65, -1.75), "two electrons, the same spin")
    rows = ladder(8, False)
    assert order(rows) == (2, 2)
    molecule_levels(c, 9.0, 0.45, rows, k=1.1, size=0.42)
    c.label((9.15, -1.75), r"\text{order} = \tfrac{6-2}{2} = 2", pos="center")
