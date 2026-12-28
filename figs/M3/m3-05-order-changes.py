"""M3, Chapter 5, fig:idx-order. Seven solids in the order of three indices, with a line for each solid. Computed from map-of-solids."""

from _propmap import FULL, MARK, SOLID, figure, index, note, page, say, tint

KEYS = ("CF", "Ao", "Pi", "Mg", "Al", "Ti", "St")


@figure("m3-05-order-changes", size=(FULL, 3.5), kind="drawing",
        alt="Three columns with the same seven solids, the best on top. For a rod that is pulled: carbon fibre in resin, alumina, then steel, magnesium, aluminium and titanium at almost one value, pine last. For a pole: carbon fibre in resin, pine, "
            "alumina, magnesium, aluminium, titanium, steel. For a plate: pine first, then carbon fibre in resin, magnesium, alumina, aluminium, titanium, steel last.")
def order(c):
    page(c, FULL, 3.5)
    xs = (2.6, 6.75, 10.9)
    place = {}
    for x, root, head in zip(xs, (1, 2, 3), ("a rod, pulled", "a pole, bent", "a plate, bent"), strict=True):
        say(c, x, 8.45, rf"\textbf{{{head}}}")
        for j, k in enumerate(sorted(KEYS, key=lambda k: -index(k, root))):
            y = 7.5 - 0.98 * j
            place[(k, root)] = (x, y)
            ink = SOLID[k]["ink"]
            c.rounded_rect(x - 1.05, y - 0.33, x + 1.05, y + 0.33, 0.12, color=ink, width=0.9, fill=tint(ink, 0.8), layer=MARK)
            c.text((x - 0.55, y), r"\strut " + k, color="ink")
            c.text((x + 0.4, y), r"\strut " + f"{index(k, root):#.3g}".rstrip("."), color="ink")
    for k in KEYS:
        thick = 2.6 if k in ("St", "Pi") else 1.2
        for root in (1, 2):
            (x0, y0), (x1, y1) = place[(k, root)], place[(k, root + 1)]
            c.segment((x0 + 1.05, y0), (x1 - 1.05, y1), color=SOLID[k]["ink"], width=thick)
    say(c, 0.45, 7.5, "best", pos="center", color="mutedtext")
    say(c, 0.45, 1.62, "last", pos="center", color="mutedtext")
    note(c, 13.3, 0.45, "computed, in GPa and g/cm³")
