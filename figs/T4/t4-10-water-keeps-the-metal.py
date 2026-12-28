"""T4, Chapter 10, fig:ole-water-keeps-the-metal. Two layers: the metal with its helpers stays in the water, the product floats on it."""

from _t4_10 import FULL, GOOD, GREY, METAL, NEW, arrow, bead, figure, math, page, says, tint, words

H = 3.1


def held(c, x, y):
    """A metal atom with three helpers. Each helper carries a charged tail."""
    for a in (100, 220, 340):
        m = math.radians(a)
        u, v = math.cos(m), math.sin(m)
        c.segment((x + 0.2 * u, y + 0.2 * v), (x + 0.72 * u, y + 0.72 * v), color=GREY, width=1.4)
        bead(c, x + 0.45 * u, y + 0.45 * v, 0.18, GREY, 0.55)
        c.circle((x + 0.78 * u, y + 0.78 * v), 0.15, n=24, fill="#ffffff", color=METAL, width=0.9, layer=3)
        c.segment((x + 0.78 * u - 0.07, y + 0.78 * v), (x + 0.78 * u + 0.07, y + 0.78 * v), color=METAL, width=1.1)
    bead(c, x, y, 0.23, NEW, 0.4)


def tail(c, x, y, a):
    m = math.radians(a)
    for k in range(4):
        bead(c, x + 0.24 * k * math.cos(m), y + 0.24 * k * math.sin(m) + 0.05 * (-1) ** k, 0.13, GOOD, 0.3 if k else 0.0)


@figure("t4-10-water-keeps-the-metal", size=(FULL, H), kind="drawing",
        alt="A vessel with two layers. In the lower layer, water, float four metal atoms, each with three helpers that end in a charge. The upper layer is butanal. "
            "Propene, carbon monoxide and hydrogen come in from below, and butanal is drawn off from the upper layer.")
def views(c):
    page(c, FULL, H)
    x0, x1 = 3.6, 10.0
    c.polygon([(x0, 1.0), (x1, 1.0), (x1, 4.35), (x0, 4.35)], fill=tint(METAL, 0.85), color=tint(METAL, 0.85), width=0.4)
    c.polygon([(x0, 4.35), (x1, 4.35), (x1, 6.5), (x0, 6.5)], fill=tint(GOOD, 0.88), color=tint(GOOD, 0.88), width=0.4)
    c.segment((x0, 4.35), (x1, 4.35), color=METAL, width=1.2)
    c.path([(x0, 7.2), (x0, 1.0), (x1, 1.0), (x1, 7.2)], color="ink", width=1.6)
    for x, y in ((4.75, 3.1), (6.35, 2.05), (7.7, 3.2), (9.05, 2.0)):
        held(c, x, y)
    for x, y, a in ((4.1, 5.6, 15), (5.5, 4.9, -10), (6.3, 5.9, 20), (7.6, 5.0, 25), (8.7, 5.9, -15), (8.9, 4.85, 5), (4.2, 4.85, 0), (6.6, 3.75, 75)):
        tail(c, x, y, a)
    arrow(c, [(10.05, 5.5), (11.4, 5.5)], colour=GOOD, width=1.8)
    words(c, 11.5, 5.5, ["butanal", "goes out"], pos="right", colour=GOOD)
    arrow(c, [(2.3, 1.6), (3.55, 1.6)], colour=GREY, width=1.8)
    words(c, 2.2, 1.6, ["propene,", r"$\mathrm{CO}$, $\mathrm{H_2}$"], pos="left", colour=GREY)
    words(c, 3.4, 5.4, "butanal", pos="left", colour=GOOD)
    words(c, 3.4, 3.4, "water", pos="left", colour=METAL)
    words(c, 10.2, 2.9, ["rhodium and", "its helpers", "stay here"], pos="right", colour=NEW)
    says(c, 13.2, 0.35, "drawn, not to scale")
