"""I3, Chapter 11: molecules, complexes in space and cards with words. fig:cbn-three-views, fig:cbn-meet, fig:cbn-danger, fig:cbn-square, fig:cbn-empty,
fig:cbn-forms, fig:cbn-orders, fig:cbn-check-zero, fig:cbn-check-count, fig:cbn-cards, fig:cbn-problem-promoter, fig:cbn-summary."""

import math

from _i3 import EMPTY, GIFT, METAL, OTHER, OXYGEN, PHOSPHINE, SHORE, bold, ce, page, panel, say
from _i3_07 import BACK, DOWN, FRONT, IODINE, LEFT, RIGHTWARD, UP, built, methyl
from _i3_11 import CARBONYL, METHYL, RHODIUM, STATION, around
from _i3_complex import Mol, draw
from chb.figlib import FULL, figure, tint

ACID = Mol([("C", (0, -0.75, 0)), ("C", (0, 0.75, 0)), ("O", (0, 1.38, 1.03)), ("O", (0, 1.42, -1.16)), ("H", (0, 2.37, -1.05)), ("H", (0, -1.14, 1.02)), ("H", (0.88, -1.14, -0.51)),
            ("H", (-0.88, -1.14, -0.51))], [(0, 1), (1, 2), (1, 3), (3, 4), (0, 5), (0, 6), (0, 7)])


@figure("i3-11-acetic-acid-three-views", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three fields. Left: a small bottle of vinegar with 100 dots, and 5 of them are filled, for a few percent of acetic acid. Middle: the molecule with two carbon atoms, on the left one three "
            "hydrogen atoms, on the right one two oxygen atoms. Right: the equation CH3OH plus CO gives CH3COOH.")
def views(c):
    page(c, FULL, 2.4)
    for x0, x1, title in ((0.1, 3.75, "what you see"), (3.95, 8.65, "the molecule"), (8.85, 13.36, "the equation")):
        panel(c, x0, 0.1, x1, 5.98, title)
    bottle = [(1.1, 0.85), (2.75, 0.85), (2.75, 3.5), (2.25, 4.15), (2.25, 4.85), (1.6, 4.85), (1.6, 4.15), (1.1, 3.5)]
    c.path(bottle, color=METAL, width=1.8, closed=True, fill="#F8FAFC")
    c.path([(1.13, 0.88), (2.72, 0.88), (2.72, 3.4), (1.13, 3.4)], color=None, fill="#F6E7C1", closed=True)
    c.rounded_rect(1.52, 4.8, 2.33, 5.15, 0.05, color=METAL, width=1.4, fill=tint(METAL, 0.4))
    c.rounded_rect(1.25, 1.6, 2.6, 2.6, 0.06, color=METAL, width=1.0, fill="white")
    say(c, 1.92, 2.1, "vinegar", size="small")
    say(c, 1.92, 0.48, "a few percent")
    spot = draw(c, (5.95, 3.35), ACID, turn=24, tilt=12, scale=1.0, letters=("C", "O"))
    say(c, spot[0][0], 1.35, "from", size="small", color="mutedtext")
    say(c, spot[0][0], 0.85, "methanol", size="small", color=METHYL)
    say(c, spot[1][0] + 0.45, 1.35, "from carbon", size="small", color="mutedtext")
    say(c, spot[1][0] + 0.45, 0.85, "monoxide", size="small", color=CARBONYL)
    for y, words, hue in ((4.75, "CH3OH", METHYL), (3.75, "CO", CARBONYL), (2.0, "CH3COOH", "#15803D")):
        say(c, 11.1, y, ce(words), color=hue, size="large")
    say(c, 11.1, 4.27, "+")
    c.arrow((11.1, 3.3), (11.1, 2.45), color=METAL, width=2.0)
    say(c, 11.1, 1.3, "made in a plant:")
    say(c, 11.1, 0.75, "not for food")


@figure("i3-11-two-carbons-must-meet", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="On the left methanol and carbon monoxide. A dotted line goes from the carbon atom of the methyl group to the carbon atom of carbon monoxide. The bond from carbon to OH in methanol is "
            "marked as the one that has to open. On the right acetic acid with the new bond between two carbon atoms.")
def meet(c):
    page(c, FULL, 2.15)
    panel(c, 0.1, 0.1, 6.95, 5.36, "what is there")
    panel(c, 7.45, 0.1, 13.36, 5.36, "what is wanted")

    def disc(x, y, words, hue, r=0.42):
        c.circle((x, y), r, fill=tint(hue, 0.78), color=hue, width=1.4)
        say(c, x, y, ce(words) if len(words) > 1 else words)
    c.segment((1.9, 3.3), (1.9, 1.9), color=OTHER, width=2.4)
    for d in (-0.13, 0.0, 0.13):
        c.segment((5.2, 3.3 + d), (6.3, 3.3 + d), color=METAL, width=1.6)
    c.segment((2.35, 3.3), (4.75, 3.3), color=GIFT, width=2.6, dash="dotted")
    disc(1.9, 3.3, "CH3", METHYL, 0.46)
    disc(1.9, 1.85, "OH", OXYGEN)
    disc(5.0, 3.3, "C", CARBONYL)
    disc(6.35, 3.3, "O", OXYGEN)
    say(c, 3.55, 3.85, "has to form", color=GIFT)
    c.path([(1.62, 2.75), (2.18, 2.45)], color=OTHER, width=2.0)
    say(c, 2.55, 2.55, "has to open", pos="right", color=OTHER)
    say(c, 1.9, 0.85, "methanol", color="mutedtext")
    say(c, 5.7, 2.35, "carbon monoxide", color="mutedtext")
    c.segment((8.9, 2.75), (10.6, 2.75), color=GIFT, width=3.4)
    for d in (-0.06, 0.06):
        c.segment((10.6 + d * 0.8, 2.75 - d * 0.6), (11.5 + d * 0.8, 3.95 - d * 0.6), color=METAL, width=1.6)
    c.segment((10.6, 2.75), (11.5, 1.55), color=METAL, width=2.0)
    disc(8.9, 2.75, "CH3", METHYL, 0.46)
    disc(10.6, 2.75, "C", CARBONYL)
    disc(11.5, 3.95, "O", OXYGEN)
    disc(11.5, 1.55, "OH", OXYGEN)
    say(c, 9.75, 0.85, "acetic acid", color="mutedtext")


RISK = (("carbon monoxide", "CO", ("extremely flammable gas,", "toxic if breathed in"), ("closed pipes, with alarms", "beside them")),
        ("iodomethane", "CH3I", ("toxic if swallowed or breathed in,", "suspected of causing cancer"), ("made in the vessel and", "used up in the vessel")),
        ("hydrogen iodide", "HI", ("severe burns of the skin", "and the eyes"), ("turned into iodomethane", "as soon as it forms")),
        ("acetyl iodide", "CH3COI", ("highly flammable, severe burns", "of the skin and the eyes"), ("water takes it apart", "at once")))


@figure("i3-11-danger-in-the-plant", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A table of four substances. Carbon monoxide: extremely flammable gas, toxic if breathed in. Iodomethane: toxic if swallowed or breathed in, suspected of causing cancer. Hydrogen iodide: "
            "severe burns. Acetyl iodide: highly flammable, severe burns. On the right the reason why nobody meets each of them in the plant.")
def danger(c):
    page(c, FULL, 2.95)
    x0, xs, top, h = 0.1, (0.3, 3.5, 9.1), 7.35, 1.58
    c.rounded_rect(x0, top - 0.62, 13.36, top, 0.05, color=None, fill=tint(SHORE, 0.72))
    for x, words in zip(xs, ("substance", "what the lists say", "why nobody meets it"), strict=True):
        say(c, x, top - 0.31, bold(words), pos="right")
    for k, (name, formula, does, why) in enumerate(RISK):
        y = top - 0.75 - h * (k + 0.5)
        say(c, xs[0], y + 0.26, name, pos="right")
        say(c, xs[0], y - 0.28, ce(formula), pos="right", color="mutedtext")
        c.path([(3.05, y - 0.3), (3.2, y - 0.3), (3.2, y + 0.3), (3.05, y + 0.3)], color=None, fill=OTHER, closed=True)
        for x, words in ((xs[1], does), (xs[2], why)):
            for j, line in enumerate(words):
                say(c, x, y + 0.26 - 0.54 * j, line, pos="right")
        c.segment((x0, y - h / 2), (13.36, y - h / 2), color=SHORE, width=0.7)


LETTERS = ("C", "O", "I", "P")


def cloud(c, p, up, hue=GIFT):
    """The pair of electrons as a lobe from p, up or down on the page."""
    pts = [(p[0] + 0.3 * math.sin(2 * math.pi * k / 40) * math.sin(math.pi * k / 40), p[1] + up * (0.32 + 0.95 * (1 - math.cos(2 * math.pi * k / 40)) / 2)) for k in range(41)]
    c.path(pts, color=hue, width=1.4, closed=True, fill=tint(hue, 0.75))


@figure("i3-11-rhodium-with-two-iodides", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="The square ion twice. From above: rhodium with two carbon monoxide side by side and two iodine atoms side by side. From the side: all in one plane, and a pair of electrons stands out above and "
            "below rhodium.")
def square(c):
    page(c, FULL, 2.3)
    for x, title in ((0.1, "from above"), (6.88, "from the side")):
        panel(c, x, 0.1, x + 6.48, 5.74, title)
    a = math.sqrt(0.5)
    corners = (("CO", (a, -a, 0)), ("CO", (a, a, 0)), ("I", (-a, -a, 0)), ("I", (-a, a, 0)))
    flat = built("Rh", *corners)
    draw(c, (3.34, 2.95), flat, turn=0, tilt=-89.9, scale=0.62, letters=LETTERS)
    say(c, 3.34, 4.75, "two carbon monoxide, side by side", size="small", color=CARBONYL)
    say(c, 3.34, 0.55, "two iodine atoms, side by side", size="small", color=IODINE)
    o = (10.12, 2.95)
    cloud(c, o, -1)
    draw(c, o, built("Rh", *corners), turn=68, tilt=9, scale=0.62, letters=LETTERS)
    cloud(c, o, 1)
    say(c, 10.65, 4.0, "a pair of electrons", pos="right", size="small", color=GIFT)
    say(c, 10.12, 0.55, "above and below: open", size="small", color=EMPTY)


def gap(c, p, r=0.3):
    c.path([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], color=EMPTY, width=1.8, closed=True, fill=tint(EMPTY, 0.9), dash="dashed")


@figure("i3-11-where-is-the-empty-place", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Left: the square ion with an empty place above and one below rhodium. Right: the acetyl complex with an acetyl group on top, three iodine atoms and one carbon monoxide round the middle, and "
            "one empty place below.")
def empty(c):
    page(c, FULL, 2.45)
    for x, k in ((0.1, 0), (6.88, 2)):
        panel(c, x, 0.1, x + 6.48, 6.12, ce(RHODIUM[k][0]) + ", 16")
    a = math.sqrt(0.5)
    for x, places in ((3.34, (1.4, -1.4)), (10.12, (-1.4,))):
        o = (x, 2.95 if x < 5 else 2.85)
        for y in places:
            c.segment((o[0], o[1] + 0.3 * y), (o[0], o[1] + 0.8 * y), color=EMPTY, width=1.2, dash="dashed")
            gap(c, (o[0], o[1] + y))
        if x < 5:
            draw(c, o, built("Rh", ("CO", (a, -a, 0)), ("CO", (a, a, 0)), ("I", (-a, -a, 0)), ("I", (-a, a, 0))), turn=22, tilt=16, scale=0.62, letters=LETTERS)
            say(c, x + 0.55, o[1] + 1.4, "empty", pos="right", color=EMPTY)
            say(c, x + 0.55, o[1] - 1.4, "empty", pos="right", color=EMPTY)
        else:
            m = built("Rh", ("I", (a, -a, 0)), ("CO", (a, a, 0)), ("I", (-a, -a, 0)), ("I", (-a, a, 0)))
            m.atom("C", (0, 0, 2.0), 0)
            k = len(m.atoms) - 1
            m.atom("O", (0, -1.04, 2.62), k).atom("C", (0, 1.28, 2.82), k)
            draw(c, o, m, turn=22, tilt=16, scale=0.62, letters=LETTERS)
            say(c, x + 1.02, o[1] + 1.62, ce("CH3"), pos="right", size="small", color=METHYL)
            say(c, x + 0.55, o[1] - 1.4, "empty", pos="right", color=EMPTY)


@figure("i3-11-three-forms-of-station-two", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three octahedral complexes with methyl on top. Left: iodine opposite methyl, and the two carbon monoxide side by side in the plane. Middle: iodine opposite methyl, and the two carbon monoxide "
            "opposite each other. Right: one carbon monoxide opposite methyl and one in the plane.")
def forms(c):
    page(c, FULL, 2.3)
    three = ((("I", DOWN), ("CO", FRONT), ("CO", RIGHTWARD), ("I", LEFT), ("I", BACK)), (("I", DOWN), ("CO", LEFT), ("CO", RIGHTWARD), ("I", FRONT), ("I", BACK)),
             (("CO", DOWN), ("CO", RIGHTWARD), ("I", LEFT), ("I", FRONT), ("I", BACK)))
    for k, (near, words) in enumerate(zip(three, (("side by side", "found"), ("opposite", "not found"), ("one under methyl", "not found")), strict=True)):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.36, 5.74, hue=GIFT if k == 0 else SHORE, fill=tint(GIFT, 0.95) if k == 0 else "white")
        assert [n for n, _ in near].count("CO") == 2 and [n for n, _ in near].count("I") == 3
        draw(c, (x + 2.15, 3.25), methyl(built("Rh", *near), 0, UP, short=True), turn=28, tilt=18, scale=0.6, letters=LETTERS)
        say(c, x + 2.42, 4.47, ce("CH3"), pos="right", color=METHYL)
        say(c, x + 2.18, 1.0, words[0])
        say(c, x + 2.18, 0.5, words[1], color=GIFT if k == 0 else "mutedtext")


ORDERS = (("rhodium", "1", "one has to be there at the pass", "comes back"), ("iodomethane", "1", "one has to come to it", "comes back"),
          ("methanol", "0", "it has its part outside the metal", "used up"), ("carbon monoxide", "0", "there already, or comes later", "used up"))


@figure("i3-11-four-orders", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="A table. Rhodium: order 1, one has to be there at the pass, it comes back. Iodomethane: order 1, one has to come to it, it comes back. Methanol: order 0, it has its part outside the metal, it "
            "is used up. Carbon monoxide: order 0, it is there already or comes later, it is used up.")
def orders(c):
    page(c, FULL, 2.15)
    xs, top, h = (0.3, 4.55, 5.75, 11.25), 5.35, 1.12
    c.rounded_rect(0.1, top - 0.66, 13.36, top, 0.05, color=None, fill=tint(SHORE, 0.72))
    for x, words, side in zip(xs, ("partner", "order", "what it says", "in one turn"), ("right", "center", "right", "right"), strict=True):
        say(c, x, top - 0.33, bold(words), pos=side)
    for k, (name, n, says, turn) in enumerate(ORDERS):
        y = top - 0.7 - h * (k + 0.5)
        hue = GIFT if n == "1" else SHORE
        say(c, xs[0], y, name, pos="right")
        c.circle((xs[1], y), 0.33, fill=tint(hue, 0.75), color=hue, width=1.5)
        say(c, xs[1], y, bold(n))
        say(c, xs[2], y, says, pos="right")
        say(c, xs[3], y, turn, pos="right", color=GIFT if turn == "comes back" else OTHER)
        c.segment((0.1, y - h / 2), (13.36, y - h / 2), color=SHORE, width=0.7)


@figure("i3-11-check-zero-order", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four cards about a wheel for A plus B to C. One: twice as much B does not change the speed. Two: the waiting species has B already. Three: B plays no part in the wheel. Four: twice as much "
            "metal gives twice the speed.")
def zero(c):
    page(c, FULL, 1.95)
    say(c, 6.73, 4.6, "A wheel for A + B")
    c.arrow((8.42, 4.6), (9.05, 4.6), color="ink", width=1.3)
    say(c, 9.35, 4.6, "C")
    cards = (("Twice as much B does", "not change the speed."), ("The species that waits", "has B already."), ("B plays no part", "in the wheel."), ("Twice as much metal", "gives twice the speed."))
    for k, words in enumerate(cards):
        x, y = 0.1 + 6.72 * (k % 2), 2.2 - 2.1 * (k // 2)
        c.rounded_rect(x, y, x + 6.54, y + 1.95, 0.15, color=SHORE, width=1.0, fill="white")
        c.circle((x + 0.6, y + 0.97), 0.32, fill=tint(GIFT, 0.8), color=GIFT, width=1.2)
        say(c, x + 0.6, y + 0.97, str(k + 1))
        for j, w in enumerate(words):
            say(c, x + 1.25, y + 1.24 - 0.54 * j, w, pos="right")


COBALT = (("HCo(CO)4", 1, 4, 0), ("HCo(CO)3", 1, 3, 0), ("HCo(CO)3(C2H4)", 1, 3, 1), ("C2H5Co(CO)3", 1, 3, 0), ("C2H5Co(CO)4", 1, 4, 0), ("C2H5COCo(CO)3", 1, 3, 0))


@figure("i3-11-check-count-aldehyde-wheel", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Six cards in no order: C2H5Co(CO)4, HCo(CO)3, C2H5COCo(CO)3, HCo(CO)4, HCo(CO)3(C2H4) and C2H5Co(CO)3. Under each is a line to write the count on.")
def six(c):
    page(c, FULL, 1.6)
    assert [9 + x + 2 * co + 2 * al for _, x, co, al in COBALT] == [18, 16, 18, 16, 18, 16]
    for k, j in enumerate((4, 1, 5, 0, 2, 3)):
        x, y = 0.1 + 4.45 * (k % 3), 2.1 - 1.98 * (k // 3)
        c.rounded_rect(x, y, x + 4.36, y + 1.85, 0.15, color=METAL, width=1.2, fill="white")
        say(c, x + 2.18, y + 1.3, ce(COBALT[j][0]), size="large")
        say(c, x + 1.55, y + 0.48, "count", color="mutedtext")
        c.segment((x + 2.2, y + 0.3), (x + 3.1, y + 0.3), color=SHORE, width=1.0)


@figure("i3-11-cards-of-the-wheel", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Fifteen cards. Five for the metal in no order: the full acetyl complex, the square, the methyl complex, the acetyl complex with one carbon monoxide, and the square again. Four arrow cards: "
            "addition, migration, a carbon monoxide comes, elimination. Two outer cards: methanol to iodomethane, acetyl iodide to the acid. Four partners: iodomethane, carbon monoxide, acetyl iodide, hydrogen iodide.")
def cards(c):
    page(c, FULL, 3.4)

    def one(x, y, w, h, rows, hue, fill="white", dash="solid"):
        c.rounded_rect(x, y, x + w, y + h, 0.12, color=hue, width=1.4, fill=fill, dash=dash)
        for k, (words, kw) in enumerate(rows):
            say(c, x + w / 2, y + h / 2 + 0.27 * (len(rows) - 1) - 0.54 * k, words, **kw)
    grey = {"color": "mutedtext", "size": "small"}
    names = [RHODIUM[k][0] for k in (3, 0, 1, 2, 0)]
    put = ((0.1, 6.95), (4.6, 6.95), (9.1, 6.95), (2.35, 5.25), (6.85, 5.25))
    for (x, y), name in zip(put, names, strict=True):
        one(x, y, 4.3, 1.55, ((ce(name), {}), (r"sum \underline{\hspace{0.8cm}}\quad Rh \underline{\hspace{0.8cm}}", grey)), METAL)
    arrows = (("addition", "+2, +2"), ("migration", r"$-$2, 0"), ("a CO comes", "+2, 0"), ("elimination", r"$-$2, $-$2"))
    for k in range(4):
        a, b = arrows[(2, 0, 3, 1)[k]]
        x = 0.1 + 3.35 * k
        c.path([(x, 3.55), (x + 2.6, 3.55), (x + 3.2, 4.22), (x + 2.6, 4.9), (x, 4.9)], color=GIFT, width=1.4, closed=True, fill=tint(GIFT, 0.93))
        say(c, x + 1.35, 4.5, a)
        say(c, x + 1.35, 3.95, b, color="mutedtext", size="small")
    for x, left, right in ((0.1, "CH3OH + HI", "CH3I + H2O"), (6.8, "CH3COI + H2O", "CH3COOH + HI")):
        c.rounded_rect(x, 1.95, x + 6.55, 3.2, 0.12, color=IODINE, width=1.4, fill=tint(IODINE, 0.94))
        for words, at in ((left, x + 1.6), (right, x + 4.9)):
            a, b = words.split(" + ")
            say(c, at, 2.58, ce(a) + " + " + ce(b))
        c.arrow((x + 3.05, 2.58), (x + 3.55, 2.58), color=METAL, width=1.4)
    for k, (name, hue) in enumerate((("CO", CARBONYL), ("CH3COI", IODINE), ("HI", IODINE), ("CH3I", IODINE))):
        one(0.1 + 3.35 * k, 0.35, 3.2, 1.2, ((ce(name), {"color": hue}),), hue, dash="dashed")
    steps = [(18 - 16, 2), (16 - 18, 0), (18 - 16, 0), (16 - 18, -2)]
    assert [b[1] - a[1] for a, b in zip(RHODIUM, (*RHODIUM[1:], RHODIUM[0]), strict=True)] == [s[0] for s in steps]


@figure("i3-11-problem-another-promoter", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="On the left the helper Z with one empty place, and an iodide that comes to it. On the right two waiting species: in the rhodium reactor the square with two carbon monoxide and two iodine atoms, "
            "in the iridium reactor the methyl complex with three iodine atoms and two carbon monoxide.")
def helper(c):
    page(c, FULL, 2.3)
    panel(c, 0.1, 0.1, 4.2, 5.74, "the helper")
    panel(c, 4.4, 0.1, 8.78, 5.74, "waits with rhodium")
    panel(c, 8.98, 0.1, 13.36, 5.74, "waits with iridium")
    c.circle((1.55, 3.2), 0.55, fill=tint(PHOSPHINE, 0.75), color=PHOSPHINE, width=1.6)
    say(c, 1.55, 3.2, "Z", size="large")
    gap(c, (2.6, 3.2), 0.33)
    c.circle((3.45, 4.35), 0.33, fill=tint(IODINE, 0.78), color=IODINE, width=1.3)
    say(c, 3.45, 4.35, ce("I^-"), size="small")
    c.arrow((3.25, 4.0), (2.85, 3.62), color=IODINE, width=1.6)
    say(c, 2.15, 1.5, "$K_Z = 10$")
    say(c, 2.15, 0.8, ce("Z") + ", no charge", color="mutedtext", size="small")
    around(c, (6.59, 3.2), "Rh", STATION[0], far=1.2, r=0.32)
    say(c, 6.59, 0.8, ce(RHODIUM[0][0]))
    around(c, (11.17, 3.2), "Ir", STATION[1], far=1.2, r=0.32)
    say(c, 11.17, 0.8, ce("[CH3Ir(CO)2I3]^-"))


@figure("i3-11-summary-slow-step", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table with rhodium and iridium side by side. Slow step: iodomethane adds; methyl moves over. Waiting species: the square; the methyl complex. Bands: 2059 and 1988; 2098 and 2045. Order in "
            "iodomethane: 1; 0. In carbon monoxide: 0; rises. In iodide: 0; falls. A helper that takes iodide: finds nothing to do; makes it faster.")
def summary(c):
    page(c, FULL, 3.1)
    rows = (("slow step", "iodomethane adds", "methyl moves over"), ("what waits", ce(RHODIUM[0][0]), ce("[CH3Ir(CO)2I3]^-")), ("its two bands", "2059, 1988", "2098, 2045"),
            ("more iodomethane", "faster", "the same"), ("more carbon monoxide", "the same", "faster"), ("more iodide", "the same", "slower"), ("a helper that takes iodide", "nothing to do", "faster"))
    xs, top, h = (0.3, 6.9, 11.15), 7.7, 0.98
    for x, name, hue in ((xs[1], "rhodium", METAL), (xs[2], "iridium", PHOSPHINE)):
        c.rounded_rect(x - 2.05, 0.1, x + 2.05, top, 0.12, color=hue, width=1.4, fill=tint(hue, 0.95))
        say(c, x, top - 0.38, bold(name), color=hue)
    hues = {"faster": "#15803D", "slower": OTHER, "the same": "mutedtext", "nothing to do": "mutedtext"}
    for k, (what, a, b) in enumerate(rows):
        y = top - 0.72 - h * (k + 0.5)
        say(c, xs[0], y, what, pos="right")
        say(c, xs[1], y, a, color=hues.get(a, "ink"))
        say(c, xs[2], y, b, color=hues.get(b, "ink"))
        c.segment((0.1, y + h / 2), (13.2, y + h / 2), color=SHORE, width=0.6)
