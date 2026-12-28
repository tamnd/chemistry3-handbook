"""T4, Chapter 11, fig:btx-check-which-isomer. Two mixtures with melting and boiling points (linstrom2026)."""

from _t4_11 import ENERGY, FULL, GREY, MASS, f, figure, hexa, math, page, words

H = 2.75


@figure("t4-11-check-which-isomer", size=(FULL, H), kind="drawing",
        alt="Mixture A: benzene, melts at 5.5 and boils at 80.1 degrees, and ortho-xylene, melts at minus 25.4 and boils at 143.9. Mixture B: phenanthrene, three rings in a bent row, melts at 99 and boils "
            "at 336, and anthracene, three rings in a straight row, melts at 216 and boils at 340.")
def draw(c):
    page(c, FULL, H)
    for x0, t in ((0.15, "mixture A"), (6.95, "mixture B")):
        c.rounded_rect(x0, 0.15, x0 + 6.5, 6.85, 0.12, color=GREY, width=0.8)
        words(c, x0 + 3.25, 6.45, t)
    hexa(c, 1.75, 4.6, 0.6, turn=30)
    hexa(c, 4.9, 4.45, 0.6, [(90, f("CH3"), "ink"), (30, f("CH3"), "ink")], turn=30)
    r = 0.45
    w = r * math.sqrt(3)
    lines = lambda x, y, ks: [c.segment(*[(x + 0.77 * r * math.cos(math.radians(30 + 60 * (k + e) + (6 if e == 0 else -6))), y + 0.77 * r * math.sin(math.radians(30 + 60 * (k + e) + (6 if e == 0 else -6))))
                                            for e in (0, 1)], width=1.2) for k in ks]                       # noqa: E731
    def six(x, y, ks):
        c.path([(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)], closed=True, width=1.2)
        lines(x, y, ks)
    x, y = 8.05, 4.2                                               # phenanthrene: the third ring sits beside the end of the row
    six(x, y, (0, 2, 4))
    six(x + w, y, (1, 5))
    six(x + 1.5 * w, y + 1.5 * r, (0, 2, 4))
    for k, ks in enumerate(((0, 2, 4), (1, 4), (1, 5))):           # anthracene
        six(10.9 + k * w, 4.45, ks if k != 2 else (1, 3, 5))
    for x, name, m, b in ((1.75, "benzene", "5.5", "80.1"), (4.9, "ortho-xylene", "$-25.4$", "143.9"), (8.5, "phenanthrene", "99", "336"), (11.68, "anthracene", "216", "340")):
        words(c, x, 2.65, name)
        words(c, x, 1.75, "melts at " + m if not m.startswith("$") else "melts at " + m, colour=MASS)
        words(c, x, 1.15, "boils at " + b, colour=ENERGY)
    words(c, 6.8, 0.0, "", gap=0) if False else None
