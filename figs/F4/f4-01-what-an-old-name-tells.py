"""F4, Chapter 1, fig:nam-tells. Ten old names, and a dot for each thing that the name tells. The last column stays empty."""

from _f4_old_names import COUNT, KINDS, MARK, MINUS, PLUS, STRUT, TEN, page, tint

from chb.figlib import FULL, figure

COLOUR = dict(zip(KINDS, ("#9D174D", PLUS, MARK, MINUS, COUNT)))
assert sum("metal" in t[4] for t in TEN) == 5 and sum(len(t[4]) for t in TEN) == 16


@figure("f4-01-what-an-old-name-tells", size=(FULL, 3.4), aspect="auto", kind="map",
        alt="A table with ten old names and dots. Sucre de saturne tells taste and metal. Vitriol de Chypre: look and place. Sel "
            "d'Epsom: place. Sel de Glauber: person. Sel marin: place. Safran de mars, beurre de zinc, cristaux de lune and lait "
            "de chaux: look and metal. Huile de vitriol: look. The last column, the whole content, has no dot.")
def what_an_old_name_tells(c):
    page(c, FULL, 3.4)
    xs = [5.0 + 1.5 * k for k in range(5)]
    for x, kind in zip(xs, KINDS):
        c.text((x, 8.2), STRUT + kind, color=COLOUR[kind])
    c.text((12.45, 8.2), STRUT + "all of it")
    c.rounded_rect(11.75, 0.1, 13.15, 7.85, 0.08, color="muted", width=0.8, fill="white")
    for k, (old, _, _, _, tells) in enumerate(TEN):
        y = 7.4 - 0.76 * k
        c.text((0.2, y), STRUT + r"\textit{" + old + "}", pos="right", gap=0)
        c.segment((0.2, y - 0.38), (11.6, y - 0.38), color="muted", width=0.35)
        for x, kind in zip(xs, KINDS):
            if kind in tells:
                c.circle((x, y), 0.17, fill=tint(COLOUR[kind], 0.3), color=COLOUR[kind], width=0.8)
