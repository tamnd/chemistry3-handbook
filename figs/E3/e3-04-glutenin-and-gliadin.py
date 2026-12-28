"""E3, Chapter 4, fig:egg-glutenin. Threads of glutenin, round gliadin, and both together. Drawn as an idea."""

from _e3_04 import FULL, GREY, PLATE, PROTEIN, card, figure, fold, page, way, wave, words

SULFUR = "#FACC15"
ROUND = "#B45309"


def bridge(c, x, y):
    for u in (-0.09, 0.09):
        c.circle((x + u, y), 0.09, color="#854D0E", fill=SULFUR, width=0.7)


def thread(c, points):
    """Chains joined end to end by bridges."""
    for p, q in zip(points, points[1:], strict=False):
        c.path(wave(p, q, 0.11, 1.6, 5 * p[0] + p[1], 40), color=PROTEIN, width=2.0)
    for x, y in points[1:-1]:
        bridge(c, x, y)


def gliadin(c, x, y, r, turn=0.0, inside=True):
    c.circle((x, y), r, color=None, fill="#FBE3C8", layer=PLATE)
    c.path(fold(x, y, r, turn), color=ROUND, width=1.5)
    if inside:
        for u, v in ((-0.3, 0.32), (0.32, -0.25)):
            bridge(c, x + u * r / 0.62, y + v * r / 0.62)


@figure("e3-04-glutenin-and-gliadin", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three panels. Glutenin: long wavy red threads made of chains that are joined end to end by pairs of yellow sulfur atoms. "
            "Gliadin: single rounded brown chains with the sulfur bridges inside. Gluten: the red threads cross as a net and the "
            "brown balls lie between them.")
def two(c):
    page(c, FULL, 2.7)
    for k, name in enumerate(("glutenin", "gliadin", "together: gluten")):
        x = 0.15 + 4.6 * k
        card(c, x, 0.2, x + 3.95, 5.95, color=GREY)
        words(c, x + 1.98, 6.4, name)
    words(c, 4.35, 3.1, "+")
    way(c, (8.75, 3.1), (9.3, 3.1))
    thread(c, [(0.35, 5.0), (1.4, 5.3), (2.5, 4.8), (3.85, 5.2)])
    thread(c, [(0.35, 3.3), (1.6, 3.0), (2.8, 3.5), (3.85, 3.2)])
    thread(c, [(0.35, 1.3), (1.2, 1.7), (2.4, 1.1), (3.85, 1.5)])
    for x, y, a in ((5.75, 4.75, 0.2), (7.55, 4.1, 1.3), (5.9, 2.6, 2.2), (7.45, 1.5, 0.7)):
        gliadin(c, x, y, 0.68, a)
    thread(c, [(9.5, 5.2), (10.5, 4.6), (11.7, 5.0), (12.95, 4.4)])
    thread(c, [(9.5, 1.9), (10.5, 2.6), (11.6, 2.0), (12.95, 2.7)])
    thread(c, [(9.7, 0.6), (10.5, 1.5), (10.5, 2.6), (10.5, 4.6), (10.0, 5.7)])
    thread(c, [(12.7, 0.6), (11.6, 2.0), (11.75, 3.5), (11.7, 5.0), (12.4, 5.7)])
    for x, y, a in ((9.95, 3.6, 0.4), (11.15, 3.3, 1.2), (12.45, 3.5, 2.0), (11.05, 1.05, 0.2), (12.75, 1.5, 1.0), (11.1, 5.45, 0.6)):
        gliadin(c, x, y, 0.33, a, False)
