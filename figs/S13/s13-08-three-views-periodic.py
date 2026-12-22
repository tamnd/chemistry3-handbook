"""S13, Chapter 8, fig:men-three-views-periodic. Four elements that stand side by side in the table, in three views."""

from _s13 import NEUTRON, PROTON, places, tile

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib.ptable import cell
from chb.figlib import elements

FOUR = [("Al", "aluminium", 13, 14, "metal"), ("Si", "silicon", 14, 14, "between"), ("P", "phosphorus", 15, 16, "nonmetal"), ("S", "sulfur", 16, 16, "nonmetal")]
AT = [(2.6, 6.9), (7.4, 6.9), (2.6, 2.6), (7.4, 2.6)]


def heap(c, x, y, colour):
    c.path([(x - 1.5, y - 0.8), (x - 0.9, y + 0.1), (x - 0.3, y + 0.75), (x + 0.2, y + 0.8), (x + 0.8, y + 0.2), (x + 1.5, y - 0.8)], closed=True, color=colour,
           width=0.9, fill=tint(colour, 0.45))
    for u, v in ((-0.8, -0.4), (-0.2, 0.2), (0.3, -0.3), (0.8, -0.5), (0.1, 0.55), (-0.4, -0.55)):
        c.circle((x + u, y + v), 0.09, color=colour, fill=colour, width=0.3)


@figure("s13-08-three-views-periodic", size=(FULL, 2.7), panels=3, kind="three-views",
        alt="Aluminium, silicon, phosphorus and sulfur in three views. What you see: a crumpled bright foil, a dark shining piece, a "
            "dark red powder and a yellow powder. What the particles are: nuclei with 13, 14, 15 and 16 protons. What the symbols "
            "say: Al, Si, P and S in one row with the numbers 13 to 16, and their four places in the outline of the table.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    x, y = AT[0]
    pts = [(-1.5, -0.6), (-1.1, 0.5), (-0.3, 0.3), (0.3, 0.8), (1.0, 0.35), (1.5, -0.3), (0.7, -0.8), (-0.2, -0.45)]
    see.path([(x + u, y + v) for u, v in pts], closed=True, color="ink", width=0.9, fill="#E5E7EB")
    for p, q in (((-1.1, 0.5), (-0.2, -0.45)), ((-0.3, 0.3), (0.7, -0.8)), ((0.3, 0.8), (0.1, -0.1)), ((1.0, 0.35), (0.2, -0.2))):
        see.segment((x + p[0], y + p[1]), (x + q[0], y + q[1]), color="muted", width=0.7)
    x, y = AT[1]
    see.path([(x - 1.3, y - 0.7), (x - 0.8, y + 0.6), (x + 0.5, y + 0.8), (x + 1.4, y - 0.1), (x + 0.6, y - 0.8)], closed=True, color="ink", width=0.9, fill="#64748B")
    see.path([(x - 0.7, y + 0.45), (x + 0.4, y + 0.62), (x + 0.1, y + 0.1)], closed=True, color=None, fill="#CBD5E1")
    heap(see, *AT[2], "#7F1D1D")
    heap(see, *AT[3], "#CA8A04")
    for (x, y), (_, name, z, n, _k) in zip(AT, FOUR, strict=True):
        see.text((x, y - 1.55), name, size="footnotesize")
        at, r = places(z + n, 0.2), 0.2
        order = sorted(range(z + n), key=lambda k: (k * 0.618034) % 1)
        for k, (u, v) in enumerate(at):
            hot = k in order[:z]
            do.circle((x + u, y + 0.15 + v), r, color="white", width=0.3, fill=PROTON if hot else NEUTRON)
        do.text((x, y - 1.55), f"{z} protons", size="footnotesize")
    for k, (s, _, z, _n, kind) in enumerate(FOUR):
        tile(symbols, 0.6 + 2.25 * k, 5.6, s, kind, top=str(z), w=2.05, h=2.7)
    symbols.text((5.0, 4.7), "each has one proton more", size="footnotesize")
    for s in elements.SYMBOLS:
        u, v = cell(s)
        hit = [k for q, _, _, _, k in FOUR if q == s]
        x, y = 0.45 + 0.48 * u, 4.1 + 0.36 * v
        symbols.path([(x - 0.24, y - 0.18), (x + 0.24, y - 0.18), (x + 0.24, y + 0.18), (x - 0.24, y + 0.18)], closed=True, color="muted", width=0.4,
                     fill="#0F6868" if hit else "white")
