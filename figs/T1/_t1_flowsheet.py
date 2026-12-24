"""Flow sheets for T1: boxes, streams with a number in a diamond, the dotted line, and the table of the streams.

    data = Streams({1: {"sugar": 150, "water": 850}, 2: {"water": 769.2}, 3: {"sugar": 150, "water": 80.8}})
    data.close([1], [2, 3])                      # stops the program when a substance does not close
    s = Sheet(c)
    s.unit("pan", 5, 3, "boil down")
    s.go(1, (1, 3), "pan", "juice")
    s.go(2, "pan", (5, 4.6), "steam", out="top", kind="gone")
    s.go(3, "pan", (9, 3), "syrup")
    s.around("pan")                              # the line of the account
    data.table(c, (1, 1.8), ["sugar", "water"])

The drawing and the table take the same numbers, so they cannot disagree. The canvas is in centimetres (_t1.page).
"""

import math

from _t1 import GREY, LINE, MARK, STRUT, arrow, dotted_box, tint, words
from chb.figlib.table import Table


class Streams(dict):
    """The number of a stream -> {substance: flow or amount}."""

    def total(self, n):
        return sum(self[n].values())

    def close(self, ins, outs, tol=0.06):
        """What goes in comes out, for each substance. Only for a box in which nothing reacts and nothing is stored."""
        for sub in {x for n in (*ins, *outs) for x in self[n]}:
            a, b = (sum(self[n].get(sub, 0) for n in side) for side in (ins, outs))
            if abs(a - b) > tol:
                raise ValueError(f"{sub} does not close: {a:g} in {ins}, {b:g} in {outs}")
        return self

    def table(self, c, at, rows, order=None, digits=0, left=None, sums="sum", height=0.46, widths=None, blank=""):
        """The table of the streams with its upper left corner at `at`: a column for each stream, a row for each substance,
        and the sum in the last row. blank stands where a stream has none of a substance. The program stops when a
        stream has a substance without a row, and when an amount is so small that it would be printed as zero."""
        order = list(order or self)
        lost = {x for n in order for x, v in self[n].items() if v} - set(rows)
        if lost:
            raise ValueError(f"no row for {sorted(lost)}")

        def number(v):
            if not v:
                return blank
            t = f"{v:,.{digits}f}" if round(abs(v), digits) >= 10000 else f"{v:.{digits}f}"
            if not t.strip("-0."):
                raise ValueError(f"{v:g} is printed as {t}: give the table more digits")
            return t

        body = [[number(self[n].get(r, 0)) for n in order] for r in rows]
        body.append([number(self.total(n)) for n in order])
        t = Table(c, body, head=[str(n) for n in order], left=[*(left or rows), sums], at=at, height=height, widths=widths)
        c.segment((t.x[0], t.bottom + height), (t.x[-1], t.bottom + height), color="muted", width=0.4)
        return t


def diamond(c, x, y, n, colour="ink", r=0.25):
    """The number of a stream in its diamond."""
    r = r if len(str(n)) < 2 else r + 0.06
    c.path([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], closed=True, color=colour, width=0.7, fill="white", layer=MARK)
    c.label((x, y), str(n), pos="center", math=False, gap=0)


class Sheet:
    """The drawing. Units have a key, so that a stream can name them."""

    def __init__(self, c):
        self.c, self.box, self.way = c, {}, []        # way: (number or None, points)

    def unit(self, key, x, y, text="", w=1.9, h=0.85, colour=GREY, k=0.9, line=0.38, strong=False):
        """A box with its middle at (x, y) and upright words, one line or a list of lines."""
        self.box[key] = (x, y, w, h)
        self.c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
                    closed=True, color=colour, width=1.5 if strong else 0.9, fill=tint(colour, k))
        if text:
            words(self.c, x, y, text, line=line)

    def port(self, key, side, shift=0.0):
        """A point on the edge of a unit. shift moves it along the edge, in centimetres."""
        x, y, w, h = self.box[key]
        return {"right": (x + w / 2, y + shift), "left": (x - w / 2, y + shift), "top": (x + shift, y + h / 2),
                "bottom": (x + shift, y - h / 2)}[side]

    def go(self, n, a, b, text="", kind="mass", out="right", into="left", via=(), leave=0.0, enter=0.0, at=0.5, side=1,
           colour=None, width=1.1, where=None, gap=3, line=0.38, dash="solid"):
        """A stream from a to b, each the key of a unit or a point. `via` are corners of its way. n is its number in the
        diamond, or None. at says where the diamond stands on the way, from 0 to 1. The words stand at the free end of the
        stream; in a stream between two units they stand beside its middle, to the left of the way for side=1. where =
        (x, y, pos) puts them somewhere else."""
        p = self.port(a, out, leave) if isinstance(a, str) else tuple(a)
        q = self.port(b, into, enter) if isinstance(b, str) else tuple(b)
        pts = [p, *via, q]
        arrow(self.c, pts, kind, colour, width, dash)
        self.way.append((n, pts))
        long = [math.dist(s, t) for s, t in zip(pts, pts[1:])]
        left = at * sum(long)
        for (s, t), d in zip(zip(pts, pts[1:]), long):
            if left <= d + 1e-9:
                break
            left -= d
        u = ((t[0] - s[0]) / d, (t[1] - s[1]) / d)
        m = (s[0] + left * u[0], s[1] + left * u[1])
        if n is not None:
            diamond(self.c, *m, n)
        if not text:
            return
        if where:
            words(self.c, where[0], where[1], text, pos=where[2], gap=gap, line=line)
        elif isinstance(a, str) and isinstance(b, str):
            off = 0.33 if n is not None else 0.0
            words(self.c, m[0] - side * off * u[1], m[1] + side * off * u[0], text,
                  pos=math.degrees(math.atan2(side * u[0], -side * u[1])), gap=gap - 2, line=line)
        else:
            e, v = (q, pts[-2]) if isinstance(a, str) else (p, pts[1])
            dx, dy = e[0] - v[0], e[1] - v[1]
            pos = ("right" if dx > 0 else "left") if abs(dx) > abs(dy) else ("above" if dy > 0 else "below")
            n_lines = 1 if isinstance(text, str) else len(text)
            up = {"above": 1, "below": -1}.get(pos, 0) * line * (n_lines - 1) / 2
            words(self.c, e[0], e[1] + up, text, pos=pos, gap=gap, line=line)

    def around(self, *keys, pad=0.3, left=None, right=None, top=None, bottom=None):
        """The dotted line round one unit or more. left, right, top and bottom give a side its own distance."""
        bs = [self.box[k] for k in keys]
        x0 = min(x - w / 2 for x, y, w, h in bs) - (pad if left is None else left)
        x1 = max(x + w / 2 for x, y, w, h in bs) + (pad if right is None else right)
        y0 = min(y - h / 2 for x, y, w, h in bs) - (pad if bottom is None else bottom)
        y1 = max(y + h / 2 for x, y, w, h in bs) + (pad if top is None else top)
        dotted_box(self.c, x0, y0, x1, y1)
        return x0, y0, x1, y1

    def crossing(self, box):
        """The numbers of the streams that cross the line `box` = (x0, y0, x1, y1), as (in, out): the program counts them.
        A stream without a number stands in the lists as None."""
        x0, y0, x1, y1 = box

        def inside(p):
            return x0 < p[0] < x1 and y0 < p[1] < y1

        ins = [n for n, w in self.way if not inside(w[0]) and inside(w[-1])]
        outs = [n for n, w in self.way if inside(w[0]) and not inside(w[-1])]
        return ins, outs


__all__ = ["LINE", "STRUT", "Sheet", "Streams", "diamond"]
