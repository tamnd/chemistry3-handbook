"""F4, Chapter 3, fig:sal-water-share. The share of water in three hydrates, by mass, from the abridged atomic weights."""

from _f4_tags import MARK, page, tint

from chb.figlib import WIDE, figure

M = {"H": 1.008, "O": 15.999, "S": 32.06, "Mg": 24.305, "Cu": 63.546, "Ca": 40.078}
ROWS = (("Mg", 7, "Epsom salt", 51.17), ("Cu", 5, "blue copper(II) sulfate", 36.08), ("Ca", 2, "gypsum", 20.93))
WATER = 2 * M["H"] + M["O"]


def share(metal, n):
    """The mass of n waters in percent of the whole hydrate."""
    return 100 * n * WATER / (M[metal] + M["S"] + 4 * M["O"] + n * WATER)


assert all(round(share(m, n), 2) == value for m, n, _, value in ROWS)


@figure("f4-03-water-share", size=(WIDE, 1.7), aspect="auto", kind="graph",
        alt="Three bars of the same length, each for the whole mass of a hydrate, with the part of the water filled. Epsom "
            "salt with seven waters is 51.2 percent water, blue copper sulfate with five waters 36.1 percent, gypsum with "
            "two waters 20.9 percent.")
def water_share(c):
    page(c, WIDE, 1.7)
    x0, long = 3.9, 6.7
    for k, (m, n, words, _) in enumerate(ROWS):
        y = 2.95 - 1.3 * k
        w = long * share(m, n) / 100
        c.text((x0 - 0.2, y + 0.55), r"\strut " + words, pos="left", gap=0)
        c.label((x0 - 0.2, y + 0.1), rf"\mathrm{{{m}SO_4\cdot {n}\,H_2O}}", pos="left", gap=0)
        c.polygon([(x0, y), (x0 + w, y), (x0 + w, y + 0.7), (x0, y + 0.7)], fill=tint(MARK, 0.62), color="ink", width=1.0)
        c.polygon([(x0 + w, y), (x0 + long, y), (x0 + long, y + 0.7), (x0 + w, y + 0.7)], color="ink", width=1.0)
        c.text((x0 + w / 2, y + 0.35), rf"\strut {share(m, n):.1f}\,\%")
        c.text((x0 + (w + long) / 2, y + 0.35), r"\strut salt", color="muted")
    c.text((x0 + 0.9, 3.95), r"\strut water", color=MARK)
