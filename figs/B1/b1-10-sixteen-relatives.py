"""B1, Chapter 10, fig:swe-sixteen. The eight D-aldohexoses as a tree over carbon 2, 3 and 4."""

from _b1 import page
from _b1_10 import CENTRE, GREY, OTHER, heading, say
from chb.figlib import FULL, figure

H = 2.75
NAMES = {"RRR": "allose", "LRR": "altrose", "RLR": "glucose", "LLR": "mannose", "RRL": "gulose", "LRL": "idose", "RLL": "galactose", "LLL": "talose"}
MEASURE = "RLR"


def differs(word):
    return sum(a != b for a, b in zip(word, MEASURE, strict=True))


assert [differs(w) for w in NAMES] == [1, 2, 0, 1, 2, 3, 1, 2]


@figure("b1-10-sixteen-relatives", size=(FULL, H), kind="graph",
        alt="A tree with three forks, for carbon 2, 3 and 4. At each fork the OH group goes left or right. Eight ends from left to right with the number of groups that differ from glucose: talose 2, mannose 1, idose 3, altrose 2, galactose 1, glucose 0, gulose 2, allose 1. The way to glucose is right, left, right, and it is thick.")
def f(c):
    page(c, FULL, H)
    ys = (6.35, 4.85, 3.35, 1.85)
    order = sorted(NAMES, key=lambda w: [ch == "R" for ch in w])
    xs = {w: 2.25 + 1.48 * k for k, w in enumerate(order)}
    place = lambda p: (sum(x for w, x in xs.items() if w.startswith(p)) / 2 ** (3 - len(p)), ys[len(p)])
    for n, k in ((0, 2), (1, 3), (2, 4)):
        say(c, 0.1, (ys[n] + ys[n + 1]) / 2, f"carbon {k}", GREY, "right")
    lines = [(w[:n], w[:n + 1]) for w in order for n in range(3)]
    for a, b in dict.fromkeys(lines):
        thick = MEASURE.startswith(b)
        c.segment(place(a), place(b), color=CENTRE if thick else GREY, width=3.0 if thick else 0.9)
    for b in dict.fromkeys(b for _, b in lines):
        (x0, y0), (x1, y1) = place(b[:-1]), place(b)
        s = 1 if b[-1] == "R" else -1
        t = 0.55 if len(b) < 3 else 0.5
        c.text((x0 + t * (x1 - x0) + s * (0.27 if len(b) < 3 else 0.32), y0 + t * (y1 - y0) + 0.1), r"\footnotesize " + ("OH right" if s > 0 else "OH left") if len(b) == 1 else r"\footnotesize " + ("right" if s > 0 else "left"),
               color="mutedtext", pos="right" if s > 0 else "left", gap=0)
    say(c, place("")[0], ys[0] + 0.3, "D-sugar: CHO above, OH of carbon 5 right")
    for w, x in xs.items():
        d = differs(w)
        (heading if w == MEASURE else say)(c, x, 1.5, NAMES[w], CENTRE if w == MEASURE else "ink")
        say(c, x, 0.95, str(d), CENTRE if d == 0 else OTHER if d == 1 else GREY)
    say(c, 13.36, 0.35, "groups that differ from glucose", GREY, "left")
