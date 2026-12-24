"""Bands with a width in proportion to the flow, for T1.

    s = Bands(c, per_cm=500)                     # 500 kg/h are one centimetre
    s.band((0, 3), (4, 3), 1000, WATER)          # between two upright cuts, with the middle of the band at y = 3
    s.ruler(0.2, 0.4, 250, "250 kg/h")

`split` divides an upright cut into the middles of its parts, from the top to the bottom, so that the bands of a unit fill it.
"""

from _t1 import MASS, tint


class Bands:
    def __init__(self, c, per_cm):
        self.c, self.per_cm = c, per_cm

    def wide(self, flow):
        """The width of a flow on the page, in centimetres."""
        return flow / self.per_cm

    def split(self, y, flows):
        """The middles of the parts of a cut with its middle at y, from the top to the bottom."""
        top, out = y + self.wide(sum(flows)) / 2, []
        for f in flows:
            out.append(top - self.wide(f) / 2)
            top -= self.wide(f)
        return out

    def band(self, p, q, flow, colour=MASS, k=0.55, n=24):
        """A band from the cut at p to the cut at q, each (x, the middle in y), with an even bend between them."""
        half = self.wide(flow) / 2
        way = [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * (3 * (i / n) ** 2 - 2 * (i / n) ** 3)) for i in range(n + 1)]
        self.c.path([(x, y + half) for x, y in way] + [(x, y - half) for x, y in reversed(way)], closed=True, color=colour,
                    width=0.5, fill=tint(colour, k))

    def ruler(self, x, y, flow, text):
        """The small ruler: this height on the page is this flow."""
        h = self.wide(flow)
        self.c.segment((x, y), (x, y + h), width=1.0)
        for e in (y, y + h):
            self.c.segment((x - 0.08, e), (x + 0.08, e), width=1.0)
        self.c.text((x + 0.08, y + h / 2), text, pos="right", gap=2)


__all__ = ["Bands"]
