"""M3, Chapter 14, fig:las-how-far-to-trust. Four counts for one kilogram of aluminium (embodied-energy)."""

from _m3_14 import FULL, METAL, figure, page, plot, says, words

ROWS = (("block, for packages", "the EPA", 134.6, None), ("as sold, a third is scrap", "a list from Bath", 155, None), ("new metal, world", "a study of 63 metals", 194, (158, 246)),
        ("with the losses of power plants", "the Department of Energy", 224, None))


@figure("m3-14-how-far-to-trust", size=(FULL, 2.6), kind="graph",
        alt="Four numbers for one kilogram of aluminium on a line from 0 to 250 megajoules: 134.6 from the EPA, 155 from a list from Bath with a third of scrap, 194 from a study of 63 metals with a bar from 158 to 246, and 224 from the Department of Energy with the losses of power plants.")
def trust(c):
    page(c, FULL, 2.6)
    at = plot(c, (5.6, 1.3, 12.5, 6.1), (0, 250), (0, 4), (0, 50, 100, 150, 200, 250), (), "MJ for one kilogram of aluminium", grid=True)
    for k, (what, who, v, span) in enumerate(ROWS):
        x, y = at(v, 3.55 - k)
        words(c, 5.35, y, [who, what], pos="left", gap=0, line=0.44)
        if span:
            (a, _), (b, _) = at(span[0], 0), at(span[1], 0)
            c.segment((a, y), (b, y), color=METAL, width=2.2)
            for u in (a, b):
                c.segment((u, y - 0.15), (u, y + 0.15), color=METAL, width=1.4)
        c.circle((x, y), 0.12, color="white", width=0.4, fill=METAL)
        words(c, x, y + 0.36, f"{v:g}")
    says(c, 5.35, 0.5, "counted, not measured")
