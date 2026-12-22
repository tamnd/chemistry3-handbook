"""F1, Chapter 6, fig:var-tile-error. The flat tile and the bent surface, for a large step and for one that is ten times smaller."""

from _f1_06 import P0, SLOPE_T, SLOPE_V, SURF, T0, TILE, V0, Surface, line, p

from chb.figlib import BACK, FULL, figure, tint


def flat(t, v):
    """The pressure on the flat tile that touches the surface at 300 K and 20 L."""
    return P0 + (SLOPE_T * (t - T0) + SLOPE_V * (v - V0)) / 1000


BIG, SMALL = (100, 10), (10, 1)
CHANGES = [(round(1000 * (flat(T0 + a, V0 + b) - P0), 1), round(1000 * (p(T0 + a, V0 + b) - P0), 1)) for a, b in (BIG, SMALL)]
assert CHANGES == [(-207.9, -138.6), (-20.8, -19.8)]


@figure("f1-06-tile-error", size=(FULL, 2.75), panels=2, kind="graph",
        alt="Two pieces of the sheet, each with a flat tile that touches it in one corner. On the left the steps are 100 kelvin and 10 "
            "litres: the sheet bends away from the tile, and at the far corner a gap is seen. The tile falls by 208 millibar and the "
            "sheet by 139. On the right the steps are 10 kelvin and 1 litre: sheet and tile lie on each other. The tile falls by 20.8 "
            "millibar and the sheet by 19.8.")
def tile_error(*panels):
    for c, (a, b), words in zip(panels, (BIG, SMALL), ("100 K and 10 L", "10 K and 1 L"), strict=True):
        low, high = flat(T0, V0 + b), p(T0 + a, V0)
        s = Surface(c, p, (T0, T0 + a), (V0, V0 + b), (low, high), size=(3.6, 3.6, 3.0), azimuth=118, elevation=17)
        ring = [(T0, V0), (T0 + a, V0), (T0 + a, V0 + b), (T0, V0 + b)]
        c.path([s.at(*q, flat(*q)) for q in ring], closed=True, fill=tint(TILE, 0.55), color=TILE, width=1.2, layer=BACK)
        s.mesh(nx=6, ny=6, k=(0.9, 0.62))
        for u, w in zip(ring, ring[1:] + ring[:1], strict=True):
            s.curve(line(u, w), width=0.9)
        far = (T0 + a, V0 + b)
        c.point(s.at(T0, V0), r=2.4)
        c.segment(s.at(*far, flat(*far)), s.at(*far), color="ink", width=1.6)
        mid = (s.at(*far, low)[0] + s.at(T0, V0)[0]) / 2
        c.text((mid, s.at(T0, V0 + b, low)[1] - 0.45), words, pos="center")
        c.text(s.at(T0, V0), "start", pos="right")
        c.text(s.at(T0 + 0.45 * a, V0 + 0.42 * b), "sheet", pos="center", halo=True, color=SURF)
        if c is panels[0]:
            c.text(s.at(T0 + 0.3 * a, V0 + b, flat(T0 + 0.3 * a, V0 + b)), "flat tile", pos="below left", color=TILE)
