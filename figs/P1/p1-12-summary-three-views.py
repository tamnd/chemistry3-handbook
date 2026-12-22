"""P1, Chapter 12, fig:mag-summary. Nitrogen and oxygen in three views, one above the other."""

from _p1_12 import DOWN, NITROGEN, OXYGEN, UP, ladder, molecule_levels, order, p_dots, poles

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p1-12-summary-three-views", size=(FULL, 3.6), kind="three-views",
        alt="Two rows of three pictures. Nitrogen: the liquid falls through the gap of a magnet; the cloud of the highest "
            "full pi orbital lies above and below the two nuclei and its electrons are a pair; the level diagram has six "
            "electrons below and none above, order 3. Oxygen: the pale blue liquid hangs between the poles; the cloud has four "
            "lobes and two single electrons with arrows that point the same way; the diagram has two single electrons in pi "
            "star, order 2.")
def summary(c):
    c.fixed = 1.0
    for x, words in ((0, "what you see"), (4.6, "one cloud of the molecule"), (9.2, "what the symbols say")):
        c.text((x, 6.35), words, pos="above", gap=2)
    s = 0.0112
    for y, electrons, liquid in ((4.4, 6, NITROGEN), (0.35, 8, OXYGEN)):
        poles(c, 0, y, gap=1.1, height=1.4, length=1.15)
        if electrons == 6:
            c.path([(-0.12, y + 1.45), (0.12, y + 1.45), (0.09, y - 1.2), (-0.07, y - 1.2)], closed=True, fill=liquid, color="ink",
                   width=0.6)
            c.circle((0.01, y - 1.45), 0.08, fill=liquid, color="ink", width=0.6)
        else:
            top = [(-0.55 + 1.1 * k / 20, 0.33 - 0.2 * (1 - (k / 10 - 1) ** 2)) for k in range(21)]
            low = [(0.55 - 1.1 * k / 20, -0.33 - 0.12 * (1 - (k / 10 - 1) ** 2)) for k in range(21)]
            c.path([(a, b + y) for a, b in top + low], closed=True, fill=liquid, color="ink", width=0.7)
        d = 109.77 if electrons == 6 else 120.752
        for a, b, w in p_dots(d, False, 1 if electrons == 6 else -1, 700):
            if abs(a) < 150 and abs(b) < 135:
                c.circle((4.6 + s * a, y + s * b), 0.02, n=8, fill=DOWN if w > 0 else UP, color=None)
        for q in (-1, 1):
            c.circle((4.6 + q * s * d / 2, y), 0.07, fill="ink", color="white", width=0.6)
            one = (6.45 + 0.14 * q, y - 0.38), (6.45 + 0.14 * q, y + 0.38)
            c.arrow(*(one if electrons == 8 or q < 0 else one[::-1]), color="ink", width=1.3)
        rows = ladder(electrons, electrons < 7)
        assert order(rows) == ((3, 0) if electrons == 6 else (2, 2))
        molecule_levels(c, 9.0, y - 0.1, rows, k=1.05, size=0.42)
        c.label((10.35, y - 0.1), rf"\text{{order }}{int(order(rows)[0])}", pos="right", gap=3)
    c.text((0, 2.35), "nitrogen falls", pos="center")
    c.text((0, -1.35), "oxygen stays", pos="center")
