"""M3, Chapter 14, fig:las-sort. Four questions of a sorting plant, a principle and no plan."""

from _m3_14 import (
    BACK,
    COPPER,
    FULL,
    GREY,
    IRON,
    METAL,
    POLYMER,
    PULL,
    WOOD,
    WRONG,
    card,
    figure,
    math,
    page,
    says,
    tint,
    words,
)


def bit(c, x, y, ink, r=0.17, seed=0):
    c.polygon([(x + r * f * math.cos(math.radians(a + 40 * seed)), y + r * f * math.sin(math.radians(a + 40 * seed))) for a, f in ((10, 1), (80, 0.8), (150, 1.1), (220, 0.9), (300, 1.05))], color=ink, width=0.8, fill=tint(ink, 0.45))


@figure("m3-14-sort-before-the-melt", size=(FULL, 3.1), kind="drawing",
        alt="Four pictures in a row. A magnet lifts pieces of steel from a belt. A magnet that turns throws pieces of aluminium and copper off the end of a belt. In water light plastics swim and heavy ones sink. A lamp and an eye tell one plastic from another by their infrared light.")
def sort(c):
    page(c, FULL, 3.1)
    cards = (("a magnet", ["pulls steel"]), ("a turning magnet", ["throws aluminium", "and copper"]), ("water", ["PE and PP swim,", "PET and PVC sink"]), ("infrared light", ["tells PET", "from PVC"]))
    for k, (head, low) in enumerate(cards):
        x = 0.1 + 3.34 * k
        card(c, x, 0.8, x + 3.2, 7.65, color=GREY)
        words(c, x + 1.6, 7.25, rf"\textbf{{{head}}}")
        words(c, x + 1.6, 1.45, low, line=0.42)
    x = 0.1
    c.polygon([(x + 0.9, 6.0), (x + 2.3, 6.0), (x + 2.3, 6.6), (x + 0.9, 6.6)], color=WRONG, width=1.1, fill=tint(WRONG, 0.6))
    words(c, x + 1.6, 6.3, "N  S")
    for i, u in enumerate((1.1, 1.6, 2.1)):
        bit(c, x + u, 5.75, IRON, seed=i)
        c.path([(x + u, 4.0), (x + u, 5.4)], arrow="->", color=IRON, width=0.9)
    c.segment((x + 0.25, 3.0), (x + 2.95, 3.0), width=2.2)
    for i, (u, ink) in enumerate(((0.5, POLYMER), (1.1, COPPER), (1.7, POLYMER), (2.3, METAL), (2.75, COPPER))):
        bit(c, x + u, 3.22, ink if ink != METAL else "#94A3B8", seed=i)
    for u in (0.6, 1.6, 2.6):
        c.circle((x + u, 2.72), 0.2, color="ink", width=1.0, fill="white")
    x = 3.44
    c.segment((x + 0.15, 4.9), (x + 1.5, 4.9), width=2.2)
    c.circle((x + 1.5, 4.45), 0.45, color="ink", width=1.2, fill=tint(WRONG, 0.75))
    c.segment((x + 1.5, 4.0), (x + 1.5, 4.9), color=WRONG, width=1.2)
    c.segment((x + 1.05, 4.45), (x + 1.95, 4.45), color=WRONG, width=1.2)
    for a, b, top, ink in ((1.6, 2.95, 1.35, "#94A3B8"), (1.6, 2.6, 1.0, COPPER)):
        pts = [(x + a + (b - a) * t, 5.1 + 4 * top * t * (1 - t) - 1.9 * t * t) for t in [i / 16 for i in range(17)]]
        c.path(pts[:-1], arrow="->", color=ink, width=1.2)
        bit(c, *pts[8], ink)
    c.path([(x + 1.85, 5.0), (x + 2.12, 4.3), (x + 2.2, 3.1)], arrow="->", color=POLYMER, width=1.2)
    bit(c, x + 2.1, 4.4, POLYMER)
    bit(c, x + 0.45, 5.1, POLYMER)
    bit(c, x + 0.95, 5.1, "#94A3B8", seed=2)
    x = 6.78
    c.polygon([(x + 0.3, 2.6), (x + 2.9, 2.6), (x + 2.9, 5.6), (x + 0.3, 5.6)], color=None, width=0, fill=tint(PULL, 0.85), layer=BACK)
    c.path([(x + 0.3, 6.0), (x + 0.3, 2.6), (x + 2.9, 2.6), (x + 2.9, 6.0)], width=1.8)
    c.segment((x + 0.3, 5.6), (x + 2.9, 5.6), color=PULL, width=1.0)
    for i, (u, v, w, ink) in enumerate(((0.8, 5.55, "PE", POLYMER), (1.7, 5.55, "PP", POLYMER), (2.4, 5.55, "PE", POLYMER), (0.9, 2.95, "PET", WOOD), (1.7, 2.95, "PVC", COPPER), (2.45, 2.95, "PET", WOOD))):
        c.circle((x + u, v), 0.33 if len(w) == 3 else 0.29, color=ink, width=1.0, fill=tint(ink, 0.72))
        words(c, x + u, v, w)
    x = 10.12
    c.polygon([(x + 0.4, 5.7), (x + 1.0, 5.7), (x + 1.2, 6.4), (x + 0.2, 6.4)], color="ink", width=1.1, fill=tint("#CA8A04", 0.5))
    words(c, x + 0.7, 6.72, "lamp")
    c.path([(x + 2.05, 6.05), (x + 2.45, 6.35), (x + 2.85, 6.05), (x + 2.45, 5.75)], closed=True, width=1.1, fill="white")
    c.circle((x + 2.45, 6.05), 0.14, width=1.0, fill="ink")
    words(c, x + 2.45, 6.72, "eye")
    c.path([(x + 0.8, 5.6), (x + 1.45, 3.55)], arrow="->", color=WRONG, width=1.3)
    c.path([(x + 1.75, 3.55), (x + 2.35, 5.65)], arrow="->", color=WRONG, width=1.3, dash="dashed")
    c.segment((x + 0.2, 2.85), (x + 3.0, 2.85), width=2.2)
    for u, w, ink in ((0.65, "PVC", COPPER), (1.6, "PET", WOOD), (2.55, "PVC", COPPER)):
        c.circle((x + u, 3.2), 0.33, color=ink, width=1.0, fill=tint(ink, 0.72))
        words(c, x + u, 3.2, w)
    says(c, 13.3, 0.35, "drawn, a principle and no plan")
