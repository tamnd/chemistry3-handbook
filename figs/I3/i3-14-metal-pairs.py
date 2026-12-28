"""I3, Chapter 14: metals that hold each other. fig:cbl-ladder, fig:cbl-rhenium, fig:cbl-clouds, fig:cbl-in-line, fig:cbl-ladder-of-the-pair,
fig:cbl-short, fig:cbl-bridges, fig:cbl-check-length, fig:cbl-length-order."""

import math

from _i3 import CHLORINE, DISC, EDGE, METAL, OTHER, OXYGEN, SHORE, bold, ce, flight, page, panel, say
from _i3_01 import MINUS, PLUS, shade
from _i3_12 import axes
from _i3_14 import HOT, rows, space
from _i3_14_clouds import NAMES, outlines
from _i3_14_clouds import page as flat
from _i3_14_places import RHENIUM, RHENIUM_TIES
from _i3_complex import seen

from chb.figlib import FULL, figure, tint

PAIRS = rows("pairs.csv")
HUE = {1: METAL, 3: "#7C3AED", 4: HOT, 5: "#B45309"}
SPOKEN = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}


def lines(c, x, y, n, hue, w=0.62, gap=0.075, width=1.5):
    """n short lines above each other: one for each pair."""
    for k in range(n):
        at = y + (k - (n - 1) / 2) * gap
        c.segment((x - w / 2, at), (x + w / 2, at), color=hue, width=width)


@figure("i3-14-ladder-of-lengths", size=(FULL, 3.35), aspect="auto", kind="graph",
        alt="Thirteen pairs of metals from chromium with 324.7 pm down to chromium with 183.5 pm, each as a mark on an axis of length with one to five short lines for the pairs. The pairs with one line stand "
            "at the long end and those with five at the short end, but in the middle one, three and four are mixed.")
def ladder(c):
    page(c, FULL, 3.35)
    low, high = 1.0, 7.75
    fx, _ = axes(c, (4.7, low, 9.9, high), (170, 340), (0, 1), xt=(180, 220, 260, 300, 340), x="distance between the metals in pm")
    for v in (180, 220, 260, 300, 340):
        c.segment((fx(v), low), (fx(v), high), color="light", width=0.6)
    for x, words, pos in ((0.1, "metals", "right"), (3.75, "pairs", "center"), (10.2, "bridges", "right")):
        say(c, x, 8.12, bold(words), pos=pos, size="footnotesize")
    order = sorted(PAIRS, key=lambda r: -float(r["length_pm"]))
    step = (high - low) / len(order)
    for k, r in enumerate(order):
        y, v, n = high - (k + 0.5) * step, float(r["length_pm"]), int(r["pairs"])
        hue = HUE[n]
        say(c, 0.1, y, f"{r['metal']}, {r['metal']}", pos="right", size="footnotesize")
        say(c, 2.9, y, f"{v:.1f} pm", pos="left", size="footnotesize")
        lines(c, 3.75, y, n, hue)
        c.segment((fx(170), y), (fx(v), y), color=tint(hue, 0.55), width=0.9)
        c.circle((fx(v), y), 0.11, fill=hue, color="white", width=0.7)
        say(c, 10.2, y, r["bridges"] if r["bridges"] != "two loose contacts" else "loose contacts", pos="right", size="footnotesize", color="mutedtext" if r["bridges"] == "none" else "ink")


def ion(c, o, turn, tilt, scale, letters=True):
    ball = lambda k: (0.31, DISC, EDGE, "Re" if letters else "") if k < 2 else (0.22, tint(CHLORINE, 0.55), CHLORINE, "Cl" if letters else "")
    return space(c, o, RHENIUM, RHENIUM_TIES, turn, tilt, scale, ball, lambda i, j: (HOT, 4.5) if (i, j) == (0, 1) else (METAL, 1.9))


@figure("i3-14-rhenium-pair", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Two rhenium atoms joined by a thick line of 223.7 pm. Each carries four chlorine atoms at a square, bent a little away from the other rhenium atom. The two squares stand exactly behind each other.")
def rhenium(c):
    page(c, FULL, 2.3)
    a = ion(c, (3.6, 2.85), 18, 16, 1.0)
    say(c, 3.6, 5.45, "from the side", size="footnotesize", color="mutedtext")
    x = (a[0][0] + a[1][0]) / 2
    c.segment((x, a[0][1] + 0.2), (x, 4.4), color=HOT, width=0.8)
    say(c, x, 4.65, "223.7 pm", size="small", color=HOT)
    ion(c, (9.9, 2.85), 84, 5, 1.0)
    say(c, 9.9, 5.45, "nearly along the line of the metals", size="footnotesize", color="mutedtext")


def shape(c, o, name, s):
    for sign, path in outlines(name):
        c.polygon([(o[0] + s * u, o[1] + s * v) for u, v in path], **shade(sign, 0.55))
    ends = [flat((0, 0, z)) for z in (-1, 1)]
    for u, v in ends:
        c.circle((o[0] + s * u, o[1] + s * v), 0.06, fill="ink", color="white", width=0.6)


@figure("i3-14-four-kinds-of-clouds", size=(FULL, 2.95), aspect="auto", kind="orbital",
        alt="Four clouds between two metal atoms. The sigma cloud lies on the line. The pi cloud has two halves above and below it, the second pi cloud two halves in front and behind. The delta cloud has four "
            "leaves at each metal that face four leaves of the other.")
def clouds(c):
    page(c, FULL, 2.95)
    words = (("σ, one", "head to head"), ("π, the first", "side to side, above and below"), ("π, the second", "side to side, in front and behind"), ("δ, one", "face to face, in four quarters"))
    for k, (name, (title, how)) in enumerate(zip(NAMES, words, strict=True)):
        x0, y0 = 0.05 + 6.73 * (k % 2), 3.85 - 3.75 * (k // 2)
        panel(c, x0, y0, x0 + 6.6, y0 + 3.6)
        say(c, x0 + 0.2, y0 + 3.28, bold(title), pos="right", size="small")
        say(c, x0 + 3.3, y0 + 0.24, how, size="footnotesize", color="mutedtext")
        shape(c, (x0 + 3.3, y0 + 1.8), name, 1.0)


def leaves(c, o, turn, r, dash, light, width):
    """Four leaves of a d orbital seen along the line of the metals."""
    for k in range(4):
        way = math.radians(turn + 90 * k)
        pts = []
        for i in range(41):
            a = math.radians(-45 + 90 * i / 40)
            d = r * abs(math.cos(2 * a))
            pts.append((o[0] + d * math.cos(way + a), o[1] + d * math.sin(way + a)))
        hue = PLUS if k % 2 == 0 else MINUS
        c.polygon(pts, fill=tint(hue, 0.6) if light else None, color=hue, width=width, dash=dash)


@figure("i3-14-chlorides-in-line", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Two views along the line of the two metals. Left: four chlorine atoms in front hide four behind, and the four leaves of the front orbital lie on those of the back orbital with the same colour. "
            "Right: the back end is turned by 45 degrees, and each front leaf lies half on a leaf of its own colour and half on one of the other.")
def line(c):
    page(c, FULL, 2.5)
    for x, turn, title, words in ((3.35, 0, "in line", "each leaf meets its own colour"), (10.1, 45, "turned by 45°", "each leaf meets both colours alike")):
        o = (x, 3.2)
        for k in range(4):                                              # the far end
            a = math.radians(45 + 90 * k + turn)
            u, v = math.cos(a), math.sin(a)
            c.segment(o, (x + 1.95 * u, 3.2 + 1.95 * v), color=SHORE, width=1.6)
            c.circle((x + 1.95 * u, 3.2 + 1.95 * v), 0.3, fill=tint(CHLORINE, 0.86), color=tint(CHLORINE, 0.35), width=1.0)
        leaves(c, o, turn, 1.75, "dashed", False, 1.6)
        for k in range(4):
            a = math.radians(45 + 90 * k)
            u, v = math.cos(a), math.sin(a)
            c.segment(o, (x + 1.8 * u, 3.2 + 1.8 * v), color=METAL, width=1.8)
            c.circle((x + 1.8 * u, 3.2 + 1.8 * v), 0.24, fill=tint(CHLORINE, 0.5), color=CHLORINE, width=1.0)
        leaves(c, o, 0, 1.55, "solid", True, 1.0)
        c.circle(o, 0.27, fill=DISC, color=EDGE, width=1.0)
        say(c, x, 6.05, bold(title), size="small")
        say(c, x, 0.72, words, size="small")
    say(c, 6.73, 0.2, "full lines: the near end; broken lines: the far end", size="footnotesize", color="mutedtext")


@figure("i3-14-ladder-of-the-pair", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="Two ladders of the same eight levels: sigma, two pi, delta, delta star, two pi star, sigma star. On the left eight electrons fill sigma, pi and delta: order 4. On the right two more stand in "
            "delta star: order 3.")
def levels(c):
    page(c, FULL, 2.75)
    heights = (("σ", 0.95, 1), ("π", 1.75, 2), ("δ", 2.6, 1), ("δ*", 3.5, 1), ("π*", 4.35, 2), ("σ*", 5.15, 1))
    for x, n, name, sums in ((3.0, 8, ce("[Re2Cl8]^2-"), r"$4 - 0 = 4$"), (9.1, 10, ce("[Os2Cl8]^2-"), r"$4 - 1 = 3$")):
        say(c, x, 6.45, name + f", {n} electrons", size="small")
        left = n
        for words, y, many in heights:
            held = []
            for _ in range(many):
                held.append("ud" if left > 0 else "")
                left -= 2 if left > 0 else 0
            loose = "*" in words
            flight(c, x, y, many, OTHER if loose else METAL, held, w=0.75, gap=0.2)
            say(c, x - 1.35, y, words, size="small", color=OTHER if loose else "ink")
        say(c, x, 0.3, "order " + sums, size="small")
    for y, words in ((1.75, "four that bind"), (4.35, "four that loosen")):
        say(c, 12.05, y, words, size="footnotesize", color="mutedtext")
    c.arrow((0.55, 0.8), (0.55, 5.6), color="ink", width=0.9)
    say(c, 0.75, 5.75, "energy, the order only", pos="right", size="footnotesize", color="mutedtext")
    c.segment((1.2, 3.05), (13.2, 3.05), color=SHORE, width=0.8, dash="dashed")


@figure("i3-14-short-is-not-strong", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Two pairs of bare atoms. Chromium: 168 pm, six pairs, 148 kilojoules per mole. Copper: 222 pm, one pair, 201 kilojoules per mole. The shorter one with more pairs is the weaker one.")
def short(c):
    page(c, FULL, 1.75)
    for x, words in ((2.6, "length"), (6.45, "pairs"), (10.4, "energy to part them")):
        say(c, x, 4.1, bold(words), size="small")
    for y, metal, length, n, energy, hue in ((2.85, "Cr", 168, 6, 148, "#7C3AED"), (1.2, "Cu", 222, 1, 201, HOT)):
        d = 0.0105 * length
        for s in (-1, 1):
            c.circle((2.6 + s * d / 2, y), 0.33, fill=DISC, color=EDGE, width=1.0)
            say(c, 2.6 + s * d / 2, y, ce(metal), size="small")
        c.segment((2.6 - d / 2, y - 0.55), (2.6 + d / 2, y - 0.55), color="ink", width=0.8)
        for s in (-1, 1):
            c.segment((2.6 + s * d / 2, y - 0.62), (2.6 + s * d / 2, y - 0.48), color="ink", width=0.8)
        say(c, 2.6 + d / 2 + 0.15, y - 0.6, f"{length} pm", pos="right", size="footnotesize")
        lines(c, 6.45, y, n, hue, w=1.0, gap=0.13, width=1.8)
        say(c, 7.25, y, str(n), pos="right", size="small")
        c.rounded_rect(8.5, y - 0.2, 8.5 + 0.0165 * energy, y + 0.2, 0.02, fill=hue, color=None)
        say(c, 8.6 + 0.0165 * energy, y, f"{energy} kJ/mol", pos="right", size="footnotesize")
    c.segment((8.5, 0.75), (8.5, 3.3), color=SHORE, width=1.0)


def pair(c, x, y, metal, ways, bridges, d=0.75, s=1.0, hue=METAL, n=0, sign="", ball=0.24, bridge=OXYGEN):
    """Two metals with neighbours at both ends and bridges above and below."""
    a, b = (x - d / 2 * s, y), (x + d / 2 * s, y)
    for k in range(bridges):
        up = (1 if k % 2 == 0 else -1) * (0.55 + 0.24 * (k // 2)) * s
        c.path([a, (x - 0.16 * s, y + up), (x + 0.16 * s, y + up), b], color=bridge, width=1.6)
    for end, sgn in ((a, -1), (b, 1)):
        for w in ways:
            p = (end[0] + sgn * 0.52 * s * math.cos(math.radians(w)), y + 0.52 * s * math.sin(math.radians(w)))
            c.segment(end, p, color=hue, width=1.4)
    if n:
        lines(c, x, y, n, HOT, w=d * s, gap=0.07 * s, width=1.2)
    for p in (a, b):
        c.circle(p, ball * s, fill=DISC, color=EDGE, width=1.0)
        say(c, *p, ce(metal), size="footnotesize" if s >= 1 else "scriptsize")
    if sign:
        say(c, x, y, sign, size="footnotesize")


@figure("i3-14-bridges-can-pull", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Two iron atoms 252 pm apart, joined by three bridges of carbon monoxide, and three more carbon monoxide at each end. Beside it two sentences: the sum with 18 says one bond from iron to iron; a "
            "computation finds none and gives the work to the three bridges.")
def bridges(c):
    page(c, FULL, 2.3)
    a, b = (2.4, 2.9), (4.7, 2.9)
    for (cx, cy), (ox, oy) in (((3.55, 4.25), (3.55, 5.05)), ((3.15, 1.75), (2.95, 1.0)), ((4.0, 1.6), (4.15, 0.85))):
        for p in (a, b):                                                # the bridge on the left below is the one behind
            c.segment(p, (cx, cy), color=tint(HOT, 0.5) if cx < 3.5 else HOT, width=2.2)
        c.segment((cx, cy), (ox, oy), color=METAL, width=2.4)
        for p, word, hue in (((cx, cy), "C", "#64748B"), ((ox, oy), "O", OXYGEN)):
            c.circle(p, 0.23, fill=tint(hue, 0.7), color=hue, width=1.0)
            say(c, *p, ce(word), size="footnotesize")
    for (x, y), s in ((a, -1), (b, 1)):
        for w in (55, 0, -55):
            u, v = s * math.cos(math.radians(w)), math.sin(math.radians(w))
            c.segment((x, y), (x + 1.05 * u, y + 1.05 * v), color=METAL, width=1.7)
            say(c, x + 1.42 * u, y + 1.32 * v, ce("CO"), size="footnotesize")
        c.circle((x, y), 0.34, fill=DISC, color=EDGE, width=1.1)
        say(c, x, y, ce("Fe"), size="small")
    c.segment((2.8, 2.9), (4.3, 2.9), color=SHORE, width=1.2, dash="dashed")
    say(c, 3.55, 3.2, "252 pm, ?", size="footnotesize")
    for y, title, one, two in ((4.75, "the sum with 18", r"8 + 6 + 3 = 17 for each iron atom", "says: one bond from iron to iron"), (2.75, "a computation", "looks where the electrons are", "finds no direct bond: the three bridges hold")):
        say(c, 7.0, y, bold(title), pos="right", size="small")
        say(c, 7.0, y - 0.48, one, pos="right", size="footnotesize")
        say(c, 7.0, y - 0.93, two, pos="right", size="footnotesize")
    say(c, 7.0, 0.65, "the crystal gives the places and no lines", pos="right", size="footnotesize", color="mutedtext")


@figure("i3-14-check-read-a-length", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="An axis of length from 220 to 238 pm with four marks. A, rhenium, 223.7 pm, four pairs, no bridge. B, tungsten, 223.4 pm, three pairs, three bridges. C, tungsten, 227.4 pm, four pairs, no bridge. "
            "D, chromium, 234.8 pm, four pairs, four bridges.")
def read(c):
    page(c, FULL, 2.35)
    get = {r["name"]: r for r in PAIRS}
    four = (("A", "octachlorodirhenate"), ("B", "tungsten(III) pair"), ("C", "tungsten(II) pair"), ("D", "chromium acetate with water"))
    fx, _ = axes(c, (0.9, 0.95, 12.9, 1.0), (220, 238), (0, 1), xt=range(220, 239, 3), x="distance between the metals in pm")
    at = {"A": 4.85, "B": 1.75, "C": 7.95, "D": 11.45}
    for letter, name in four:
        r = get[name]
        v, n, b = float(r["length_pm"]), int(r["pairs"]), SPOKEN.get(r["bridges"], 0)
        x = at[letter]
        c.segment((fx(v), 0.98), (fx(v), 1.5), color=HUE[n], width=1.0)
        c.segment((fx(v), 1.5), (x, 2.2), color=HUE[n], width=1.0)
        c.circle((fx(v), 0.98), 0.1, fill=HUE[n], color="white", width=0.7)
        pair(c, x, 3.75, r["metal"], (35, -35) if b == 4 else (50, 0, -50), b, s=1.45, d=0.95, ball=0.22)
        say(c, x, 5.75, bold(letter), size="small")
        say(c, x, 5.35, f"{n} pairs, " + ("no bridge" if not b else f"{r['bridges']} bridges"), size="footnotesize")
        say(c, x, 2.42, f"{v:.1f} pm", size="footnotesize")


@figure("i3-14-length-and-order", size=(FULL, 1.5), aspect="auto", kind="graph",
        alt="An axis of length from 170 to 340 pm with ten marks, from J at 183.5 pm through I, H, G, F, E and D to C, B and A at 324.7 pm. The marks carry letters and no names.")
def order(c):
    page(c, FULL, 1.5)
    want = (324.7, 304.2, 290.3, 256.1, 234.8, 227.4, 223.7, 223.4, 201.6, 183.5)
    assert all(any(abs(float(r["length_pm"]) - v) < 1e-9 for r in PAIRS) for v in want)
    fx, _ = axes(c, (0.6, 1.1, 12.9, 1.15), (170, 340), (0, 1), xt=range(180, 341, 20), x="distance between two metal atoms in pm")
    shift = {"F": (0.2, 1.3), "E": (0.3, 0.85), "G": (0.05, 1.75), "H": (-0.35, 1.2)}
    for letter, v in zip("ABCDEFGHIJ", want, strict=True):
        dx, up = shift.get(letter, (0, 0.85))
        p = (fx(v) + dx, 1.12 + up)
        c.segment((fx(v), 1.12), p, color=HOT, width=0.8)
        c.circle((fx(v), 1.12), 0.09, fill=HOT, color="white", width=0.6)
        c.circle(p, 0.25, fill="white", color=HOT, width=1.0)
        say(c, *p, letter, size="footnotesize")


def check():
    a, b = seen((0, -1.118, 0), 0, 0), seen((0, 1.118, 0), 0, 0)
    assert abs(math.dist(a, b) - 2.236) < 1e-9 and len(PAIRS) == 13
    assert set(HUE) == {int(r["pairs"]) for r in PAIRS}


check()
