"""The drawing of a band of lines, with the rules of Table F in docs/plan/volumes/P5.md. The numbers come from `band` and
`turning_lines` in _p5_numbers.py: this file only draws them.

A band is a list of (letter, J of the lower state, place, strength). `to` is a function that takes a place and a height from
0 to 1 to a point of the picture, for example `frame.to` of a Frame or `lambda x, h: (…, …)` on a plain canvas.

    lines = band(*from_lines()[:3], d=from_lines()[3])
    teeth(c, lines, to, colour=TURN)                       # one stick for each line
    curve(c, lines, to, 2700, 3080, width=2.0)             # as a machine with this width sees it: say the width on the page
    name(c, line(lines, "R", 2), to)                       # the name R(2) above its line
"""

from _p5 import STRUT
from _p5_numbers import gauss


def line(lines, letter, j):
    """The one line with this letter and this lower J."""
    for one in lines:
        if one[0] == letter and one[1] == j:
            return one
    raise KeyError(f"{letter}({j}) is not in the band")


def merged(*bands):
    """Several bands as one, for example the two twins: a list of (lines, share). The strongest line of the first one stays 1."""
    return sorted(((a, j, p, s * share) for lines, share in bands for a, j, p, s in lines), key=lambda x: x[2])


def teeth(c, lines, to, colour="ink", width=1.2, least=0.004, down=False):
    """One stick for each line. A line weaker than `least` is left out."""
    for _, _, p, s in lines:
        if s >= least:
            c.segment(to(p, 0), to(p, -s if down else s), color=colour, width=width)


def seen(lines, x, width, shape=gauss):
    """The height at the place x when each line has the full width `width` at half its height."""
    reach = 4 * width if shape is gauss else 60 * width
    return sum(s * shape(x, p, width) for _, _, p, s in lines if abs(x - p) < reach)


def curve(c, lines, to, low, high, width, shape=gauss, colour="ink", line_width=1.0, steps=1400, top=None, down=False):
    """The band as one curve between two places. The highest point is 1, or `top` divides the heights, so that two curves can
    be compared. The number that divided is given back. The caption says "drawn with a width of"."""
    xs = [low + (high - low) * k / steps for k in range(steps + 1)]
    ys = [seen(lines, x, width, shape) for x in xs]
    top = top or max(ys)
    c.path([to(x, -y / top if down else y / top) for x, y in zip(xs, ys, strict=True)], color=colour, width=line_width)
    return top


def name(c, one, to, pos="above", size="small", colour="ink", gap=2):
    """The name of a line, such as R(2), at the end of its stick."""
    letter, j, p, s = one
    c.text(to(p, s), STRUT + f"{letter}({j})", pos=pos, size=size, color=colour, gap=gap)
