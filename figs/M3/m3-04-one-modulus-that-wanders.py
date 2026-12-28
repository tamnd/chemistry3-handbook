"""M3, Chapter 4, section 2. The slope of the eleven curves over three ranges, beside the known modulus."""

# names
from _m3 import CRACK, LINE, dot, line, page, plot, rect, says, words
from _m3_04 import NAMES, TINTS, bars, kind, numbers

from chb.figlib import FULL, MARK, figure
# end

H = 3.4
KNOWN = {"steel-1018": 200, "steel-4130": 200, "brass": 106, "copper": 110, "aluminium": 68}


@figure("m3-04-one-modulus-that-wanders", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eleven columns, one for each bar, with a red line at the known modulus of the metal: 200 gigapascals for steel, 106 for brass, 110 for copper, 68 for aluminium. In each column three points show the slope of the measured curve over three ranges of load. For steel 4130 they run from 199 to 327 in the first bar and from 138 to 164 in the second. For brass and copper they lie between 71 and 125. For aluminium all six lie between 62 and 67, close to the line.")
def wander(c):
    page(c, FULL, H)
    names = list(bars())
    at = plot(c, (1.6, 2.0, 13.0, 7.4), (0, 11.6), (0, 350), (), (0, 50, 100, 150, 200, 250, 300, 350), "", "slope in GPa", grid=True)
    where, x, last = {}, 0.1, None
    for name in names:
        x += 0.9 if kind(name) == last else 1.25 if last else 0.6
        last = kind(name)
        where[name] = x
    for k in KNOWN:
        xs = [where[n] for n in names if kind(n) == k]
        c.segment(at(xs[0] - 0.45, KNOWN[k]), at(xs[-1] + 0.45, KNOWN[k]), color=CRACK, width=2.0)
        words(c, at(sum(xs) / len(xs), 0)[0], 1.2, NAMES[k])
    for name, x in where.items():
        n, colour = numbers(name), TINTS[kind(name)]
        p, q, r = at(x - 0.2, n["low"]), at(x, n["modulus"]), at(x + 0.2, n["high"])
        c.path([p, q, r], color=colour, width=1.0)
        c.circle(p, 0.09, fill="#ffffff", color=colour, width=1.3, layer=MARK)
        dot(c, *q, colour=colour, r=0.12)
        rect(c, r[0] - 0.09, r[1] - 0.09, r[0] + 0.09, r[1] + 0.09, colour=colour, width=1.3, fill="#ffffff", layer=MARK)
        words(c, at(x, 0)[0], 1.68, name[-1], colour="mutedtext")
    X, Y = 7.4, 7.0
    for k, (what, t) in enumerate((("ring", r"from 2 to 15\,\% of the largest load"), ("dot", r"from 15 to 45\,\%"), ("box", r"from 30 to 45\,\%"), ("line", "the value of others"))):
        y = Y - 0.44 * k
        if what == "ring":
            c.circle((X, y), 0.09, fill="#ffffff", color=LINE, width=1.3, layer=MARK)
        elif what == "dot":
            dot(c, X, y, colour=LINE, r=0.12)
        elif what == "box":
            rect(c, X - 0.09, y - 0.09, X + 0.09, y + 0.09, colour=LINE, width=1.3, fill="#ffffff", layer=MARK)
        else:
            c.segment((X - 0.2, y), (X + 0.2, y), color=CRACK, width=2.0)
        words(c, X + 0.25, y, t, pos="right")
    says(c, 13.35, 0.3, "measured by the class, our own evaluation")
