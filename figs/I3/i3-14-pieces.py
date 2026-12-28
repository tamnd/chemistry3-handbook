"""I3, Chapter 14: pieces that look alike. fig:cbl-same-hole, fig:cbl-pieces, fig:cbl-tetrahedrane, fig:cbl-fails, fig:cbl-check-build, fig:cbl-caps,
fig:cbl-name-the-piece, fig:cbl-missing-corner, fig:cbl-corner-answer."""

import math

from _i3 import CARBON, DISC, EDGE, HYDROGEN, METAL, OXYGEN, SHORE, bold, ce, page, panel, say
from _i3_01 import shade, table
from _i3_14 import HOT, empty, piece
from _i3_complex import seen

from chb.figlib import FULL, figure, tint

GROUP = {"C": 4, "P": 5, "W": 6, "Cr": 6, "Mn": 7, "Re": 7, "Fe": 8, "Os": 8, "Co": 9, "Ir": 9, "Ni": 10}


def lacks(centre, pairs=0, singles=0, ring=False, charge=0):
    """How many electrons a piece needs for 8 or 18."""
    full = 8 if centre in ("C", "P") else 18
    return full - (GROUP[centre] + 2 * pairs + singles + (5 if ring else 0) - charge)


def half(c, o, centre, back, neighbours, far, turn, tilt, scale):
    """A piece with its open side to the right and a little to the reader. neighbours are places round the line, back is the one behind."""
    put = lambda p: (o[0] + scale * seen(p, turn, tilt)[0], o[1] + scale * seen(p, turn, tilt)[1])
    things = [(seen(p, turn, tilt)[2], p, w, hue) for p, w, hue in neighbours + back]
    for depth, p, w, hue in sorted((t for t in things if t[0] <= 0), key=lambda t: t[0]):
        ball(c, put, p, w, hue)
    pts = []
    for i in range(-30, 31):                                            # the cloud: a drop round the open direction
        a = math.radians(1.5 * i)
        d = far * math.cos(2 * a)
        pts.append(put((0, d * math.cos(a), d * math.sin(a))))
    c.polygon([put((0, 0, 0)), *pts], **shade(1, 0.6))
    c.circle(put((0, 0.62 * far, 0)), 0.07, fill=HOT, color=HOT, width=0.5)
    c.circle(put((0, 0, 0)), 0.34, fill=centre[1], color=centre[2], width=1.1)
    say(c, *put((0, 0, 0)), ce(centre[0]), size="footnotesize")
    for depth, p, w, hue in sorted((t for t in things if t[0] > 0), key=lambda t: t[0]):
        ball(c, put, p, w, hue)


def ball(c, put, p, w, hue):
    (x, y), (u, v) = put((0, 0, 0)), put(p)
    d = math.dist((x, y), (u, v))
    k = 0.34 / d
    c.segment((x + k * (u - x), y + k * (v - y)), (u, v), color=METAL, width=1.9)
    c.circle((u, v), 0.27, fill=tint(hue, 0.75), color=hue, width=1.0)
    say(c, u, v, ce(w), size="scriptsize")


@figure("i3-14-same-hole", size=(FULL, 2.2), aspect="auto", kind="orbital",
        alt="Left a carbon atom with three hydrogen atoms bent away from the open side, right a manganese atom with five carbon monoxide. Each has one cloud that points to the open side, with one dot for one electron.")
def same(c):
    page(c, FULL, 2.2)
    hyd = [((math.cos(math.radians(a)), -0.36, math.sin(math.radians(a))), "H", HYDROGEN) for a in (40, 160, 280)]
    half(c, (2.7, 2.9), ("C", tint(CARBON, 0.6), CARBON), [], hyd, 1.75, 28, 14, 1.25)
    co = [((1.25 * math.cos(math.radians(a)), -0.05, 1.25 * math.sin(math.radians(a))), "CO", OXYGEN) for a in (45, 135, 225, 315)]
    half(c, (9.4, 2.9), ("Mn", DISC, EDGE), [((0, -1.3, 0), "CO", OXYGEN)], co, 1.75, 28, 14, 1.25)
    for x, f, words in ((3.1, "CH3", "7 electrons, one is lacking for 8"), (9.8, "Mn(CO)5", "17 electrons, one is lacking for 18")):
        say(c, x, 5.2, ce(f), size="normalsize")
        say(c, x, 0.4, words, size="footnotesize")


ROWS = ((1, "CH3", (0,), "Mn(CO)5", (0,), 7, 5, ("Re(CO)5", "(C5H5)Fe(CO)2", "Fe(CO)5^+")),
        (2, "CH2", (30, -30), "Fe(CO)4", (30, -30), 8, 4, ("Ru(CO)4", "Os(CO)4")),
        (3, "CH", (50, 0, -50), "Co(CO)3", (50, 0, -50), 9, 3, ("Rh(CO)3", "Ir(CO)3")))


@figure("i3-14-table-of-pieces", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Three rows. One hole: CH3 and Mn(CO)5 with seven d electrons; cousins Re(CO)5, C5H5 Fe(CO)2, Fe(CO)5 plus. Two holes: CH2 and Fe(CO)4 with eight; cousins of ruthenium and osmium. Three holes: CH and "
            "Co(CO)3 with nine; cousins of rhodium and iridium.")
def pieces(c):
    page(c, FULL, 2.7)
    c.rounded_rect(0.1, 6.05, 13.36, 6.7, 0.05, color=None, fill=tint(SHORE, 0.72))
    for x, words in ((0.95, "holes"), (3.0, "carbon"), (6.35, "metal"), (8.95, "built from"), (11.7, "with the same holes")):
        say(c, x, 6.37, bold(words), size="small")
    assert (lacks("C", 0, 3), lacks("C", 0, 2), lacks("C", 0, 1)) == (1, 2, 3) == (lacks("Mn", 5), lacks("Fe", 4), lacks("Co", 3))
    assert lacks("Fe", 5, charge=1) == 1 == lacks("Fe", 2, ring=True)
    for k, (n, a, ways, b, ways2, d, pairs, others) in enumerate(ROWS):
        y = 5.05 - 2.0 * k
        say(c, 0.95, y, bold(str(n)))
        piece(c, 2.75, y, a, ways, CARBON, far=0.72)
        piece(c, 5.95, y, b, ways2, METAL, far=0.72)
        say(c, 8.95, y + 0.22, rf"$d^{{{d}}}$ with", size="footnotesize")
        say(c, 8.95, y - 0.22, f"{('three', 'four', 'five')[pairs - 3]} neighbours", size="footnotesize")
        at = y + 0.45 * (len(others) - 1) / 2
        for w in others:
            say(c, 11.7, at, ce(w), size="footnotesize")
            at -= 0.45
        c.segment((0.1, y - 1.0), (13.36, y - 1.0), color=SHORE, width=0.7)


CORNERS = ((0.0, 1.0), (-0.95, -0.35), (0.95, -0.35), (0.12, -0.95))
LINES = ((1, 2), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3))


def cage(c, x, y, kinds, s=1.0, r=0.27):
    """Four corners that all hold each other. The line at the back comes first."""
    at = [(x + s * u, y + s * v) for u, v in CORNERS]
    for i, j in LINES:
        gone = kinds[i] == "" or kinds[j] == ""
        c.segment(at[i], at[j], color=HOT if gone else METAL, width=1.6 if (i, j) != (1, 2) else 1.1, dash="dashed" if gone else "solid")
    for k, (p, q) in enumerate(at):
        if kinds[k] == "":
            empty(c, p, q, 0.24)
            continue
        metal = kinds[k] in GROUP and kinds[k] not in ("C", "P")
        c.circle((p, q), r + 0.04 * metal, fill=DISC if metal else tint(CARBON if kinds[k] != "P" else "#7C3AED", 0.75), color=EDGE if metal else CARBON, width=1.1)
        say(c, p, q, ce(kinds[k]), size="footnotesize")
    return at


@figure("i3-14-from-tetrahedrane-to-cobalt", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Five cages, each with four corners that all hold each other. The first has four corners CH, then three CH and one cobalt, two and two, one CH and three cobalt, and the last has four cobalt corners.")
def cages(c):
    page(c, FULL, 1.75)
    for k in range(5):
        x = 1.35 + 2.69 * k
        kinds = ["Co" if i < k else "C" for i in (0, 3, 2, 1)]
        kinds = [kinds[0], kinds[3], kinds[2], kinds[1]]
        assert kinds.count("Co") == k
        cage(c, x, 2.55, kinds)
        names = (ce("(CH)4"), ce("(CH)3Co(CO)3"), ce("(CH)2Co2(CO)6"), ce("(CH)Co3(CO)9"), ce("Co4(CO)12"))
        say(c, x, 0.95, names[k], size="footnotesize")
    say(c, 6.73, 0.3, "C stands for CH, and Co stands for " + ce("Co(CO)3"), size="footnotesize", color="mutedtext")
    say(c, 6.73, 4.1, "each corner has three hands", size="footnotesize", color="mutedtext")


@figure("i3-14-where-it-fails", size=(FULL, 1.6), aspect="auto", kind="story",
        alt="A table. Two pieces Fe(CO)4: foretold Fe2(CO)8 like ethylene, found only in a frozen matrix. Three pieces: foretold a triangle like cyclopropane, found a triangle with two carbon monoxide in bridges. Three "
            "pieces Os(CO)4: foretold and found the same triangle.")
def fails(c):
    page(c, FULL, 1.6)
    rows = [("pieces", "foretold", "found", "what they could not know"),
            ("two " + ce("Fe(CO)4"), ce("Fe2(CO)8") + ", like ethylene", "only in a frozen matrix", "a further CO comes in"),
            ("three " + ce("Fe(CO)4"), "a triangle", "two CO are bridges", "a CO can hold two metals"),
            ("three " + ce("Os(CO)4"), "a triangle", "the same triangle", "here nothing was missing")]
    table(c, 0.1, 3.95, (2.35, 3.2, 3.8, 3.9), rows, h=0.95, size="footnotesize", tone={3: tint("#15803D", 0.9)})


def six(c, items, xs, ys, dot, far=0.68):
    for k, (letter, words, ways, w) in enumerate(items):
        x, y = xs[k % 3], ys[k // 3]
        metal = words not in ("CH3", "CH2", "CH", "P")
        if letter:
            say(c, x - w - 0.45, y, bold(letter))
        piece(c, x, y, words, ways, METAL if metal else CARBON, far=far, w=w, dot=dot)


@figure("i3-14-check-build-from-pieces", size=(FULL, 1.6), aspect="auto", kind="structure",
        alt="Six pieces with open places: A CH3 with one, B CH2 with two, C Co(CO)3 with three, D Re(CO)5 with one, E Os(CO)4 with two, F Fe(CO)5 with a plus sign and one.")
def build(c):
    page(c, FULL, 1.6)
    items = (("A", "CH3", (0,), 0.5), ("B", "CH2", (30, -30), 0.5), ("C", "Co(CO)3", (50, 0, -50), 0.78), ("D", "Re(CO)5", (0,), 0.78), ("E", "Os(CO)4", (30, -30), 0.78), ("F", "Fe(CO)5^+", (0,), 0.85))
    six(c, items, (1.9, 6.3, 10.9), (3.1, 1.0), False)


@figure("i3-14-problem-name-the-piece", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Six pieces with open squares. A Re(CO)5 one, B Os(CO)4 two, C Ir(CO)3 three, D C5H5 Fe(CO)2 one, E C5H5 W(CO)2 three, F Cr(CO)5 one.")
def name(c):
    page(c, FULL, 1.75)
    items = (("A", "Re(CO)5", (0,), 0.78), ("B", "Os(CO)4", (30, -30), 0.78), ("C", "Ir(CO)3", (50, 0, -50), 0.78), ("D", "(C5H5)Fe(CO)2", (0,), 1.22), ("E", "(C5H5)W(CO)2", (50, 0, -50), 1.18), ("F", "Cr(CO)5", (0,), 0.78))
    assert [lacks("Re", 5), lacks("Os", 4), lacks("Ir", 3), lacks("Fe", 2, ring=True), lacks("W", 2, ring=True), lacks("Cr", 5)] == [1, 2, 3, 1, 3, 2]
    six(c, items, (2.0, 6.6, 11.1), (3.35, 1.15), False)


SIX = (("CH", 0.45), ("CH2", 0.5), ("P", 0.4), ("Fe(CO)3", 0.78), ("(C5H5)W(CO)2", 1.18), ("Ni(CO)3", 0.78))


@figure("i3-14-problem-missing-corner", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="A cage with three corners of cobalt with three carbon monoxide each. The fourth corner is an open square with three broken lines to it. Beside it six pieces: CH, CH2, P, Fe(CO)3, C5H5 W(CO)2 and Ni(CO)3.")
def missing(c):
    page(c, FULL, 1.75)
    cage(c, 2.3, 2.45, ("", "Co", "Co", "Co"), 1.35, 0.3)
    say(c, 2.3, 0.35, "Co stands for " + ce("Co(CO)3"), size="footnotesize", color="mutedtext")
    say(c, 9.0, 3.9, "Which piece fits into the empty corner?", size="small")
    for k, (words, w) in enumerate(SIX):
        piece(c, (6.1, 9.0, 11.9)[k % 3], (2.75, 1.3)[k // 3], words, (), METAL if "(" in words else CARBON, w=w)


@figure("i3-14-answer-missing-corner", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Five cages with three cobalt corners. The fourth corner is CH, P, tungsten with a ring and two carbon monoxide, iron with three carbon monoxide and the whole cage with charge minus, and nickel with three "
            "carbon monoxide and the whole cage with charge plus.")
def answer(c):
    page(c, FULL, 1.75)
    assert [lacks("C", 0, 1), lacks("P"), lacks("W", 2, ring=True), lacks("Fe", 3, charge=-1), lacks("Ni", 3, charge=1)] == [3] * 5
    for k, (kind, words, charge) in enumerate((("C", "CH", ""), ("P", "P", ""), ("W", "(C5H5)W(CO)2", ""), ("Fe", "Fe(CO)3", "-"), ("Ni", "Ni(CO)3", "+"))):
        x = 1.35 + 2.69 * k
        cage(c, x, 2.6, (kind, "Co", "Co", "Co"), 0.9)
        if charge:
            for s in (-1, 1):
                c.path([(x + s * 1.1, 3.95), (x + s * 1.25, 3.95), (x + s * 1.25, 1.35), (x + s * 1.1, 1.35)], color="ink", width=1.0)
            say(c, x + 1.12, 4.2, "$-$" if charge == "-" else "$+$", size="small")
        say(c, x, 0.85, ce(words), size="footnotesize")
        say(c, x, 0.35, "no charge" if not charge else ("one more electron" if charge == "-" else "one electron less"), size="footnotesize", color="mutedtext")


def slip(c, x, y, words, corners, w=2.0, h=1.15, fold=0.42):
    """A slip of paper with folded corners. corners counts from the upper right one against the clock."""
    at = ((x + w / 2, y + h / 2, -1, -1), (x - w / 2, y + h / 2, 1, -1), (x - w / 2, y - h / 2, 1, 1), (x + w / 2, y - h / 2, -1, 1))
    pts = []
    for k, (p, q, u, v) in enumerate(at):
        if k in corners:
            two = [(p + fold * u, q), (p, q + fold * v)]
            pts += two[::-1] if k in (0, 2) else two
        else:
            pts.append((p, q))
    c.polygon(pts, fill="#FFFBEB", color=EDGE, width=1.1)
    for k in corners:
        p, q, u, v = at[k]
        c.polygon([(p + fold * u, q), (p, q + fold * v), (p + fold * u, q + fold * v)], fill=tint("#B45309", 0.55), color=EDGE, width=1.0)
    say(c, x, y, ce(words), size="small")


@figure("i3-14-caps-of-paper", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="Three slips of paper: CH3 with one corner folded over, CH2 with two, CH with three. Below, two slips with one folded corner each move together, and then the two corners sit hooked into each other.")
def caps(c):
    page(c, FULL, 2.6)
    for x, words, corners, name_ in ((2.3, "CH3", (0,), "one hand"), (6.73, "CH2", (0, 1), "two hands"), (11.15, "CH", (0, 1, 2), "three hands")):
        slip(c, x, 5.35, words, corners)
        say(c, x, 4.35, name_, size="footnotesize")
    panel(c, 0.1, 0.1, 13.36, 3.95)
    slip(c, 1.6, 1.75, "CH3", (0,))
    slip(c, 5.1, 2.6, "Mn(CO)5", (2,))
    c.arrow((2.75, 2.15), (3.35, 2.15), color=HOT, width=1.3)
    c.arrow((3.95, 2.15), (3.45, 2.15), color=HOT, width=1.3)
    say(c, 3.35, 0.5, "fold, and push the folds under each other", size="footnotesize")
    c.arrow((6.45, 2.1), (7.35, 2.1), color="ink", width=1.4)
    slip(c, 9.0, 1.7, "CH3", (0,))
    slip(c, 10.6, 2.45, "Mn(CO)5", (2,))
    c.circle((9.8, 2.08), 0.5, fill=None, color=HOT, width=1.4)
    say(c, 9.8, 0.5, "hooked: no hand is free", size="footnotesize")
