"""F4, Chapter 1, fig:nam-drawers. Five drawers for old names, each name as it stands in the list of 1787."""

from _f4_names import COUNT, MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

DRAWERS = (("taste and smell", "#9D174D", ("sucre de saturne", "vinaigre de saturne", "air puant du soufre")),
           ("look and colour", PLUS, ("vitriol bleu", "beurre d'antimoine", "lait de chaux")),
           ("place", MARK, ("sel d'Epsom", "vitriol de Chypre", "bleu de Prusse")),
           ("planet", COUNT, ("cristaux de lune", "safran de mars", "sel de jupiter")),
           ("person", MINUS, ("sel de Glauber", "sel de Seignette", "liqueur de Libavius")))


@figure("f4-01-where-names-come-from", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A chest with five drawers and three old French names in each. Taste and smell: sucre de saturne, vinaigre de saturne, "
            "air puant du soufre. Look and colour: vitriol bleu, beurre d'antimoine, lait de chaux. Place: sel d'Epsom, vitriol de "
            "Chypre, bleu de Prusse. Planet: cristaux de lune, safran de mars, sel de jupiter. Person: sel de Glauber, sel de "
            "Seignette, liqueur de Libavius.")
def where_names_come_from(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.1, 0.1, 13.36, 7.25, 0.1, color="muted", width=1.2, fill="#F4F2EC")
    for k, (head, colour, names) in enumerate(DRAWERS):
        y = 6.02 - 1.4 * k
        c.rounded_rect(0.3, y - 0.15, 13.16, y + 1.12, 0.08, color=colour, width=0.9, fill=tint(colour, 0.88))
        c.text((0.55, y + 0.48), STRUT + head, pos="right", gap=0, color=colour)
        for j, name in enumerate(names):
            x = 3.65 + 3.13 * j
            c.rounded_rect(x, y + 0.1, x + 3.0, y + 0.87, 0.06, color="muted", width=0.6, fill="white")
            c.text((x + 1.5, y + 0.48), STRUT + r"\textit{" + name + "}")
