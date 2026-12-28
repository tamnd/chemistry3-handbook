"""I3, Chapter 5, the opening and the exit. fig:mca-opening, fig:mca-sentence, fig:mca-strengths, fig:mca-valley, fig:mca-beta, fig:mca-needs,
fig:mca-frames, fig:mca-check-exit."""

from _i3 import EDGE, EMPTY, METAL, OTHER, RIGHT, SHORE, SOFT, WRONG, bold, page, panel, say
from _i3_alkyl import at, carbon, empty, group, hexamethyl, hs, hydrogen, line, metal
from _i3_complex import draw

from chb.figlib import FULL, figure, tint

COLOURS = "real"


@figure("i3-05-opening-gone-and-still-there", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Left, a copper atom with a chain of four carbon atoms; below, the copper with a hydrogen atom, and butene that goes away. Right, a ball model: "
            "a tungsten atom with six methyl groups, three above and three below.")
def opening(c):
    page(c, FULL, 2.9)
    panel(c, 0.1, 0.1, 6.6, 7.25, "gone")
    panel(c, 6.85, 0.1, 13.35, 7.25, "still there")
    say(c, 3.35, 6.35, "copper with a butyl group")
    o = (0.9, 5.05)
    pts = [o, at(o, 1.15, 0.35), at(o, 2.3, -0.1), at(o, 3.45, 0.35), at(o, 4.65, -0.1)]
    for p, q in zip(pts, pts[1:], strict=False):
        line(c, p, q)
    metal(c, o, "Cu")
    for p, w in zip(pts[1:], ("CH_2", "CH_2", "CH_2", "CH_3"), strict=True):
        group(c, p, w)
    c.arrow((3.35, 4.45), (3.35, 3.55), color="ink", width=1.6)
    o = (1.0, 2.55)
    line(c, o, at(o, 0.85, 0))
    metal(c, o, "Cu")
    hydrogen(c, at(o, 0.85, 0), True, 0.22)
    pts = [(2.65, 1.75), (3.75, 1.3), (4.85, 1.75), (5.95, 1.3)]
    for k, (p, q) in enumerate(zip(pts, pts[1:], strict=False)):
        line(c, p, q, 2 if k == 0 else 1)
    for p, w in zip(pts, ("CH_2", "CH", "CH_2", "CH_3"), strict=True):
        group(c, p, w)
    say(c, 4.35, 0.6, "butene came out", color=WRONG)
    say(c, 10.1, 6.35, "tungsten with six methyl groups")
    draw(c, (10.1, 3.75), hexamethyl(), 38, 10, 0.72, letters=("C",), size=0.92)
    say(c, 10.1, 0.6, "six bonds to carbon, and nothing else")


@figure("i3-05-wrong-sentence-with-date", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A line of years from top to bottom with five sentences. 1848, 1859, 1955 and 1968 lead to the sentence that these bonds are weak. 1973 is marked with "
            "another colour and says that the old view must be discarded.")
def sentence(c):
    page(c, FULL, 3.0)
    rows = (("1848", "Zinc holds two ethyl groups. The first of its kind.", "Frankland's find, in our words", METAL),
            ("1859", "``a rich harvest can scarcely fail to be reaped''", "Buckton, before he tried silver, copper and platinum", METAL),
            ("1955", "``much less stable and accessible'': this ``is quite true''", "a review of the alkyls of transition metals", WRONG),
            ("1968", "``By any criterion, simple transition metal alkyls are unstable''", "another writer, quoted by Wilkinson", WRONG),
            ("1973", "The view that the bond is weak ``must be discarded''", "Wilkinson, with six methyl groups on one tungsten atom", RIGHT))
    c.segment((1.0, 0.75), (1.0, 6.95), color=SHORE, width=2.0)
    for k, (year, words, who, hue) in enumerate(rows):
        y = 6.9 - 1.5 * k
        c.rounded_rect(0.35, y - 0.3, 1.65, y + 0.3, 0.1, color=hue, width=1.3, fill="white")
        say(c, 1.0, y, bold(year))
        say(c, 2.05, y + 0.05, words, pos="right")
        say(c, 2.05, y - 0.45, who, pos="right", size="small", color="mutedtext")


@figure("i3-05-bond-strengths-measured", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Five bars for the mean energy of a bond to a methyl group: tungsten 158 with an error of 6, lead 160, zinc 184, germanium about 265, silicon about 330 kJ/mol. "
            "Beside tungsten and lead, which are marked, stands what happens: one gives off methane at room temperature, the other can be boiled whole.")
def strengths(c):
    page(c, FULL, 2.75)
    x0, k = 1.9, 5.0 / 350
    c.rounded_rect(0.1, 4.05, 13.35, 6.0, 0.12, color=None, fill=tint(EMPTY, 0.9))
    say(c, x0, 6.45, bold("kJ/mol for one bond"), pos="right")
    say(c, 8.0, 6.45, bold("what people saw"), pos="right")
    rows = (("W", "158 $\\pm$ 6", 158, "methane comes out at room", "temperature"), ("Pb", "160", 160, "boils at 110 °C, and one can", "boil it without breaking it"),
            ("Zn", "184", 184, "", ""), ("Ge", "about 265", 265, "", ""), ("Si", "about 330", 330, "", ""))
    for n, (m, words, v, a, b) in enumerate(rows):
        y = 5.5 - 0.98 * n
        hue = OTHER if n == 0 else METAL
        c.label((0.95, y), rf"\mathrm{{{m}{{-}}CH_3}}", pos="center", gap=0)
        c.polygon([(x0, y - 0.24), (x0 + k * v, y - 0.24), (x0 + k * v, y + 0.24), (x0, y + 0.24)], fill=tint(hue, 0.62), color=hue, width=1.0)
        if n == 0:
            c.segment((x0 + k * 152, y), (x0 + k * 164, y), color="ink", width=1.4)
            for e in (152, 164):
                c.segment((x0 + k * e, y - 0.12), (x0 + k * e, y + 0.12), color="ink", width=1.4)
        say(c, x0 + k * v + 0.18, y, words, pos="right")
        if a:
            say(c, 8.0, y + 0.23, a, pos="right", size="small")
            say(c, 8.0, y - 0.2, b, pos="right", size="small")
    c.segment((x0, 1.15), (x0, 5.95), color="ink", width=0.9)
    say(c, 8.0, 3.45, "Titanium has bonds about as stiff", pos="right", size="small")
    say(c, 8.0, 3.0, "as those of Si, Ge, Sn and Pb. Its", pos="right", size="small")
    say(c, 8.0, 2.55, "tetramethyl is gone above $-70$ °C.", pos="right", size="small")
    c.segment((7.8, 2.35), (7.8, 3.65), color=OTHER, width=1.6)
    say(c, 0.2, 0.55, "Two equal bars, two different fates. So the bar does not tell the fate.", pos="right", color=EDGE)


def smooth(pts, n=24):
    """A soft line through the points: between two of them the height goes like half a wave."""
    import math
    out = []
    for (a, p), (b, q) in zip(pts, pts[1:], strict=False):
        out += [(a + (b - a) * t / n, p + (q - p) * (1 - math.cos(math.pi * t / n)) / 2) for t in range(n)]
    return [*out, pts[-1]]


@figure("i3-05-valley-and-wall", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two curves with valleys of the same depth. Left the wall goes up to a high plain where the two pieces are apart. Right a low pass leads out of the valley to a "
            "deeper one. A ball lies in each first valley.")
def valley(c):
    page(c, FULL, 2.6)
    panel(c, 0.1, 0.1, 6.6, 6.5)
    panel(c, 6.85, 0.1, 13.35, 6.5)
    top, low = 5.0, 1.9
    left = smooth([(0.5, 5.4), (1.9, low), (4.2, top)]) + [(6.2, top)]
    right = smooth([(7.25, 5.4), (8.65, low), (10.2, 3.15), (12.2, 1.05), (13.0, 1.45)])
    c.path(left, color=METAL, width=2.4)
    c.path(right, color=METAL, width=2.4)
    for x, y in ((1.9, low), (8.65, low)):
        c.circle((x, y + 0.24), 0.2, fill=tint(OTHER, 0.4), color=OTHER, width=1.2)
    c.segment((1.9, low), (4.9, low), color=SHORE, width=1.0, dash="dashed")
    c.arrow((4.6, 3.4), (4.6, top - 0.06), color="ink", width=1.0)
    c.arrow((4.6, 3.5), (4.6, low + 0.04), color="ink", width=1.0)
    say(c, 4.75, 3.65, "the depth:", pos="right", size="small")
    say(c, 4.75, 3.2, "the strength", pos="right", size="small")
    say(c, 4.75, 2.75, "of the bond", pos="right", size="small")
    say(c, 4.9, 5.45, "two pieces, apart", size="small")
    say(c, 3.35, 0.75, "The way out costs the full depth.")
    c.segment((8.65, top), (13.1, top), color=SHORE, width=1.0, dash="dashed")
    say(c, 10.9, 5.45, "two pieces, apart", size="small")
    c.segment((8.65, low), (10.95, low), color=SHORE, width=1.0, dash="dashed")
    c.arrow((10.2, 2.5), (10.2, 3.1), color=OTHER, width=1.2)
    c.arrow((10.2, 2.6), (10.2, low + 0.04), color=OTHER, width=1.2)
    say(c, 10.45, 3.55, "the pass", pos="right", size="small", color=OTHER)
    say(c, 12.45, 2.35, "other", size="small")
    say(c, 12.45, 1.95, "molecules", size="small")
    say(c, 9.4, 0.75, "The way out has a low pass.")


@figure("i3-05-beta-hydrogen-shown", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Four chains on a metal M. Methyl: one carbon atom with three open hydrogen atoms. Ethyl: the second carbon has three filled hydrogen atoms. Butyl: the second "
            "carbon has two filled hydrogen atoms. Neopentyl: the second carbon holds three methyl groups and no hydrogen.")
def beta(c):
    page(c, FULL, 2.5)
    xs = (1.45, 4.55, 8.05, 11.75)
    for x, name, n in zip(xs, ("methyl", "ethyl", "butyl", "neopentyl"), ("no second carbon", "3 beta hydrogens", "2 beta hydrogens", "no beta hydrogen"), strict=True):
        say(c, x, 5.95, bold(name))
        say(c, x, 0.35, n, size="small", color=RIGHT if n.startswith("no") else WRONG)
    for x in (2.95, 6.15, 9.95):
        c.segment((x, 0.4), (x, 6.0), color="light", width=0.8)
    y = 1.35
    m = (1.45, y)
    a = at(m, 0, 1.2)
    line(c, m, a)
    metal(c, m)
    hs(c, a, (170, 90, 10))
    carbon(c, a, word=r"\alpha")
    m = (4.05, y)
    a, b = at(m, 0, 1.2), at(m, 0.95, 1.85)
    line(c, m, a)
    line(c, a, b)
    metal(c, m)
    hs(c, a, (190, 120))
    hs(c, b, (100, 25, -50), 0.5, (0, 1, 2), 0.19)
    carbon(c, a, word=r"\alpha")
    carbon(c, b, word=r"\beta")
    m = (7.0, y)
    a, b, d, e = at(m, 0, 1.2), at(m, 0.85, 1.75), at(m, 0.85, 2.85), at(m, 1.85, 3.35)
    line(c, m, a)
    line(c, a, b)
    line(c, b, d)
    line(c, d, e)
    metal(c, m)
    hs(c, a, (190, 120))
    hs(c, b, (15, -50), 0.5, (0, 1), 0.19)
    carbon(c, a, word=r"\alpha")
    carbon(c, b, word=r"\beta")
    group(c, d, "CH_2")
    group(c, e, "CH_3")
    m = (10.95, y)
    a, b = at(m, 0, 1.2), at(m, 0.85, 1.75)
    line(c, m, a)
    line(c, a, b)
    for way in ((-0.3, 1.0), (0.95, 0.75), (0.95, -0.45)):
        line(c, b, at(b, *way))
        group(c, at(b, *way), "CH_3")
    metal(c, m)
    hs(c, a, (190, 120))
    carbon(c, a, word=r"\alpha")
    carbon(c, b, word=r"\beta")


@figure("i3-05-three-things-it-needs", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="A tinted sheet with four atoms in it: a metal M, the alpha carbon above it, the beta carbon to the right and a filled hydrogen atom that looks at a dashed square "
            "beside the metal. The square has the word empty. Three numbers point to the hydrogen, the square and the sheet.")
def needs(c):
    page(c, FULL, 2.55)
    c.polygon([(0.5, 0.75), (6.2, 0.75), (6.9, 5.85), (1.2, 5.85)], fill=tint(EMPTY, 0.9), color=EMPTY, width=0.9)
    m = (2.3, 1.75)
    a, b = at(m, 0.05, 1.95), at(m, 1.75, 2.35)
    h, e = at(m, 2.0, 1.2), at(m, 1.55, 0)
    line(c, m, a)
    line(c, a, b)
    line(c, b, h)
    c.arrow(at(h, -0.1, -0.32), at(e, 0.13, 0.4), color=OTHER, width=1.3)
    metal(c, m, r=0.45)
    carbon(c, a, 0.3, r"\alpha", "normalsize")
    carbon(c, b, 0.3, r"\beta", "normalsize")
    hydrogen(c, h, True, 0.25, "normalsize")
    empty(c, e, 0.33)
    rows = ((1, "a hydrogen atom on the beta carbon", at(h, 0.3, 0.05), 4.55), (2, "an empty place beside the chain", at(e, 0.4, 0), 3.05),
            (3, "all four in one plane,", (6.45, 1.4), 1.55))
    for n, words, spot, y in rows:
        c.path([(7.35, y), (7.05, y), spot], color=SHORE, width=1.0)
        c.circle((7.6, y), 0.25, fill="white", color=EDGE, width=1.1)
        c.label((7.6, y), str(n), pos="center", gap=0)
        say(c, 8.0, y, words, pos="right")
    say(c, 8.0, 1.1, "the hydrogen on the side of the metal", pos="right")


@figure("i3-05-exit-in-four-frames", size=(FULL, 2.55), aspect="auto", kind="mechanism",
        alt="Four frames. 1: a metal with an ethyl group above and an empty place beside it, count 16. 2: the chain leans and a filled hydrogen atom of its beta carbon touches the "
            "place, count 18. 3: the hydrogen atom sits on the metal and ethene lies above it, count 18. 4: ethene leaves, the upper place is empty, count 16.")
def frames(c):
    page(c, FULL, 2.55)
    titles = ("the chain waits", "the chain leans", "H has gone over", "ethene leaves")
    for k in range(4):
        x = 0.05 + 3.36 * k
        panel(c, x, 0.05, x + 3.24, 6.4)
        c.circle((x + 0.38, 6.02), 0.22, fill="white", color=EDGE, width=1.0)
        c.label((x + 0.38, 6.02), str(k + 1), pos="center", gap=0, size="small")
        say(c, x + 0.68, 6.02, titles[k], pos="right", size="small")
        n = (16, 18, 18, 16)[k]
        c.rounded_rect(x + 1.12, 0.25, x + 2.12, 0.8, 0.1, color=METAL, width=1.0, fill=SOFT if n == 16 else tint(RIGHT, 0.82))
        say(c, x + 1.62, 0.53, bold(str(n)))
        m = (x + 1.0, 1.85)
        side, up = at(m, 1.2, 0), at(m, 0, 1.3)
        if k == 0:
            a, b = up, at(m, 1.05, 1.95)
            line(c, m, a)
            line(c, a, b)
            hs(c, a, (185, 115), 0.44)
            hs(c, b, (100, 35), 0.46)
            hs(c, b, (-35,), 0.48, (0,), 0.2)
            empty(c, side)
        elif k == 1:
            a, b, h = up, at(m, 1.15, 1.5), at(m, 1.15, 0.72)
            line(c, m, a)
            line(c, a, b)
            line(c, b, h)
            line(c, m, h, dash="dashed", colour=OTHER, width=1.6)
            hs(c, a, (185, 115), 0.44)
            hs(c, b, (80, 15), 0.46)
            hydrogen(c, h, True, 0.2)
        else:
            y = 1.35 if k == 2 else 2.55
            a, b = at(m, -0.12, y), at(m, 0.88, y + 0.1)
            if k == 2:
                line(c, m, at(m, 0.38, y + 0.05), dash="dashed", colour=OTHER, width=1.6)
            line(c, a, b, 2)
            hs(c, a, (150, 215) if k == 3 else (170, 110), 0.44)
            hs(c, b, (30, -35) if k == 3 else (70, 10), 0.44)
            line(c, m, side)
            hydrogen(c, side, True, 0.2)
            if k == 3:
                empty(c, at(m, 0, 1.05), below=False)
                c.arrow(at(m, 0.5, 2.95), at(m, 0.9, 3.75), color="ink", width=1.4)
        metal(c, m)
        carbon(c, a)
        carbon(c, b)


@figure("i3-05-check-has-it-an-exit", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Five metals M. A: an ethyl group and a dashed square. B: a propyl group, and lines to other neighbours on all places. C: a neopentyl group and a square. D: a carbon "
            "atom with hydrogen, methyl and ethyl, and a square. E: a ring of the metal and four CH2 groups, and a square.")
def exits(c):
    page(c, FULL, 2.6)
    boxes = ((0.05, 3.35, 4.4, 6.55, "A"), (4.55, 3.35, 8.9, 6.55, "B"), (9.05, 3.35, 13.4, 6.55, "C"), (0.05, 0.05, 6.6, 3.2, "D"), (6.8, 0.05, 13.4, 3.2, "E"))
    spots = {}
    for x0, y0, x1, y1, n in boxes:
        panel(c, x0, y0, x1, y1)
        say(c, x0 + 0.3, y1 - 0.35, bold(n))
        spots[n] = (x0 + 1.05, y0 + 0.95)
    o = spots["A"]
    pts = [at(o, 0, 1.2), at(o, 1.0, 1.6)]
    line(c, o, pts[0])
    line(c, *pts)
    group(c, pts[0], "CH_2")
    group(c, pts[1], "CH_3")
    metal(c, o)
    empty(c, at(o, 1.15, 0))
    o = spots["B"]
    pts = [at(o, 0, 1.2), at(o, 1.0, 1.6), at(o, 2.0, 1.2)]
    line(c, o, pts[0])
    line(c, pts[0], pts[1])
    line(c, pts[1], pts[2])
    for p, w in zip(pts, ("CH_2", "CH_2", "CH_3"), strict=True):
        group(c, p, w)
    for way in ((0.85, 0.0), (-0.75, 0.0), (0, -0.72), (0.5, 0.45), (-0.5, -0.45)):
        line(c, o, at(o, *way))
        c.circle(at(o, *way), 0.13, fill=SHORE, color=EDGE, width=0.9)
    metal(c, o)
    say(c, 6.75, 3.95, "all places full", pos="right", size="footnotesize")
    o = spots["C"]
    a, b = at(o, 0, 1.2), at(o, 1.1, 1.2)
    line(c, o, a)
    line(c, a, b)
    for way in ((-0.2, 0.6), (0.95, 0.45), (0.95, -0.4)):
        line(c, b, at(b, *way))
        group(c, at(b, *way), "CH_3")
    group(c, a, "CH_2")
    group(c, b, "C")
    metal(c, o)
    empty(c, at(o, 1.15, 0))
    o = at(spots["D"], 0.75, 0)
    a = at(o, 0.5, 1.25)
    ends = (at(a, -0.95, 0.35), at(a, 0.4, 0.68), at(a, 1.1, 0.0))
    line(c, o, a)
    for p, w in zip(ends, ("CH_3", "H", "CH_2"), strict=True):
        line(c, a, p)
    q = at(a, 2.3, 0.25)
    line(c, ends[2], q)
    for p, w in ((a, "C"), (ends[0], "CH_3"), (ends[1], "H"), (ends[2], "CH_2"), (q, "CH_3")):
        group(c, p, w)
    metal(c, o)
    empty(c, at(o, 1.4, 0))
    o = (8.55, 1.3)
    ring = [at(o, 0.55, 1.15), at(o, 1.95, 1.15), at(o, 2.35, 0.0), at(o, 1.2, -0.75)]
    for p, q in zip([o, *ring], [*ring, o], strict=True):
        line(c, p, q)
    for p in ring:
        group(c, p, "CH_2")
    metal(c, o)
    empty(c, at(o, -0.95, 0))
