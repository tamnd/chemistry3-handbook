"""I3, front matter: the four questions on one complex, the count card, the fourteen chapters with three ways through them, and the rules of the home
labs in eight small pictures. fig:i3-four-questions, fig:i3-count-card, fig:i3-chapter-graph, fig:i3-safety-page."""

import math

from _i3 import EDGE, EMPTY, GIFT, METAL, OTHER, SHORE, bold, ce, page, panel, say
from _i3_07 import built
from _i3_complex import draw
from chb.figlib import FULL, figure, tint

LETTERS = ("C", "O", "I", "P")
RED, SKIN, CLOTH, WOOD = "#B3261E", "#F1D3B8", tint("#5B8DB8", 0.6), "#E3D5C0"


@figure("i3-00-four-questions", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="In the middle a flat complex: rhodium with two carbon monoxide and two iodine atoms, and an empty square above and below it. Four fields stand round it. "
            "1, how many electrons: 9 and 4 and 2 and 1 are 16. 2, where is an empty place: above and below. 3, which step can come next: iodomethane is added, and 16 "
            "becomes 18. 4, what was measured: twice the iodomethane gives twice the speed, and twice the carbon monoxide gives the same speed.")
def four(c):
    page(c, FULL, 3.1)
    o, a = (6.73, 3.95), math.sqrt(0.5)
    for s in (1.35, -1.35):
        c.segment((o[0], o[1] + 0.3 * s), (o[0], o[1] + 0.8 * s), color=EMPTY, width=1.2, dash="dashed")
        q, r = (o[0], o[1] + s), 0.26
        c.path([(q[0] - r, q[1] - r), (q[0] + r, q[1] - r), (q[0] + r, q[1] + r), (q[0] - r, q[1] + r)], color=EMPTY, width=1.6, closed=True, fill=tint(EMPTY, 0.9), dash="dashed")
    draw(c, o, built("Rh", ("CO", (a, -a, 0)), ("CO", (a, a, 0)), ("I", (-a, -a, 0)), ("I", (-a, a, 0))), turn=22, tilt=16, scale=0.52, letters=LETTERS)
    say(c, 6.73, 6.35, ce("[Rh(CO)2I2]^-"))
    say(c, 6.73, 1.35, "the rhodium of", size="small", color="mutedtext")
    say(c, 6.73, 0.9, "Chapter 11", size="small", color="mutedtext")
    fields = ((0.1, 4.05, "1", "How many electrons?", ("rhodium 9, two CO 4,", "two iodine 2, charge 1", bold("16"))),
              (8.61, 4.05, "2", "Where is an empty place?", ("above and below", "the flat square", bold("two places"))),
              (0.1, 0.1, "3", "Which step can come next?", ("iodomethane is added:", "two new neighbours,", bold("16 becomes 18"))),
              (8.61, 0.1, "4", "What was measured?", (ce("CH3I") + r" $\times\,2$: speed $\times\,2$", r"CO $\times\,2$: same speed", bold("so this step is slow"))))
    for x, y, n, title, lines in fields:
        panel(c, x, y, x + 4.75, y + 3.7, "", fill="white")
        c.circle((x + 0.42, y + 3.24), 0.27, fill=METAL, color=METAL, width=0.8)
        say(c, x + 0.42, y + 3.24, bold(n), color="white")
        say(c, x + 0.82, y + 3.24, title, pos="right", size="small", color=GIFT)
        for k, line in enumerate(lines):
            say(c, x + 0.3, y + 2.35 - 0.72 * k, line, pos="right", size="small")


CARD = (("formula", ce("IrCl(CO)(PPh3)2"), "with the charge, if it has one"), ("what each one gives", "Cl 1, CO 2, phosphines 4", "cut each bond in the middle"),
        ("oxidation number", "I", "assigned, not measured"), ("d electrons", "8", "group 9 less 1"), ("neighbours, shape", "4, a flat square", "from a crystal, if there is one"),
        ("total", bold("16"), r"$9 + 1 + 2 + 4$"), ("empty place", "yes, two", "above and below the square"), ("measured", "a crystal at 120 K: flat", "or the word ``open''"))
ASKS = {5: "1", 6: "2", 7: "4"}


@figure("i3-00-count-card", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A card with eight lines for the complex IrCl(CO)(PPh3)2. What each one gives: chlorine 1, carbon monoxide 2, two phosphines 4. Oxidation number I. d electrons 8. "
            "Four neighbours, a flat square. Total 16. Empty place: yes, two. Measured: a crystal at 120 kelvin. On the right a short hint for each line. The line of the total "
            "answers question 1, the empty place question 2, the measurement question 4, and question 3 has no line.")
def card(c):
    page(c, FULL, 2.95)
    h, top = 0.72, 7.1
    c.rounded_rect(0.1, top - 8 * h - 0.12, 8.0, top + 0.12, 0.14, color=METAL, width=1.6, fill="white")
    for k, (line, words, hint) in enumerate(CARD):
        y = top - (k + 0.5) * h
        if k in ASKS:
            c.rounded_rect(0.22, y - h / 2 + 0.05, 7.88, y + h / 2 - 0.05, 0.06, color=None, fill=tint(GIFT, 0.88))
            c.circle((8.5, y), 0.25, fill=METAL, color=METAL, width=0.8)
            say(c, 8.5, y, bold(ASKS[k]), color="white", size="small")
        if k:
            c.segment((0.22, y + h / 2), (7.88, y + h / 2), color=SHORE, width=0.5)
        say(c, 0.35, y, line, pos="right", color="mutedtext")
        say(c, 3.75, y, words, pos="right")
        say(c, 8.95, y, hint, pos="right", size="small")
    c.circle((0.48, 0.62), 0.25, fill="white", color=METAL, width=1.2)
    say(c, 0.48, 0.62, bold("3"), size="small", color=METAL)
    say(c, 0.95, 0.62, "Which step can come next? No line has it. You read it from the other lines.", pos="right", size="small")


CHAPTERS = ("The Sandwich That Nobody Ordered", "Counting to 18", "Carbon Monoxide", "Alkenes, Alkynes and Rings", "Alkyls, Carbenes and Hydrides",
            "Phosphines and N-Heterocyclic Carbenes", "Oxidative Addition and Reductive Elimination", "Insertion and Elimination", "Polar Metals", "Hydrogenation", "Carbonylation",
            "Making Chains", "Exchange of Partners", "Bonds in Nature and at the Edge")
PARTS = (("I", "bonds", 1, 6, "#1D4ED8"), ("II", "steps", 7, 9, "#0F6868"), ("III", "cycles", 10, 14, "#B45309"))
NEEDS = ((2, 9), (7, 10), (7, 11), (8, 10), (8, 11), (8, 12), (5, 13), (7, 13), (2, 14), (5, 14), (7, 14))
INKS = {9: "#0F6868", 10: "#1D4ED8", 11: "#B45309", 12: "#6B7280", 13: "#86198F", 14: "#BE123C"}
WAYS = ((("the whole", "book"), tuple(range(1, 15)), "#475569"), (("catalysts", "at work"), (1, 2, 3, 6, 7, 8, 10, 11, 13), "#B45309"),
        (("bonds and", "structure"), (1, 2, 3, 4, 5, 9, 14), "#1D4ED8"))


@figure("i3-00-chapter-graph", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="A list of the fourteen chapters in three parts: I bonds, Chapters 1 to 6; II steps, 7 to 9; III cycles, 10 to 14. Curves on the left join chapters: 2 to 9; 7 and 8 to 10 "
            "and 11; 8 to 12; 5 and 7 to 13; 2, 5 and 7 to 14. Three columns of dots on the right are the three ways: the whole book; how a catalyst works, Chapters 1, 2, 3, 6, 7, "
            "8, 10, 11 and 13; bonds and structure, Chapters 1, 2, 3, 4, 5, 9 and 14.")
def graph(c):
    page(c, FULL, 3.5)
    y = {n: 7.45 - 0.54 * (n - 1) for n in range(1, 15)}
    for sign, name, a, b, ink in PARTS:
        c.path([(2.1, y[b] - 0.25), (13.36, y[b] - 0.25), (13.36, y[a] + 0.25), (2.1, y[a] + 0.25)], fill=tint(ink, 0.92), color=None, closed=True)
        say(c, 12.95, (y[a] + y[b]) / 2 + 0.25, bold(sign), color=ink)
        say(c, 12.85, (y[a] + y[b]) / 2 - 0.25, name, color=ink, size="small")
    for a, b in NEEDS:
        mid, half, deep = (y[a] + y[b]) / 2, (y[a] - y[b]) / 2 - 0.05, 0.16 + 0.14 * (b - a)
        way = [(2.03 - deep * math.sin(t * math.pi / 40), mid + half * math.cos(t * math.pi / 40)) for t in range(41)]
        c.path(way[:-2], color=INKS[b], width=1.0)
        c.arrow(way[-4], way[-1], color=INKS[b], width=1.0)
    for n, name in enumerate(CHAPTERS, 1):
        say(c, 2.7, y[n], str(n), pos="left")
        say(c, 2.85, y[n], name, pos="right", size="small")
    for (head, those, ink), x in zip(WAYS, (9.45, 10.8, 12.15), strict=True):
        for j, t in enumerate(head):
            say(c, x, 8.5 - 0.4 * j, t, color=ink, size="small")
        c.segment((x, y[min(those)]), (x, y[max(those)]), color=SHORE, width=0.8)
        for n in those:
            c.circle((x, y[n]), 0.13, fill=ink, color=ink, width=0.6)


RULES = (("no child under", "six, no animal"), ("an adult, where", "the page says so"), ("blunt scissors,", "sitting, closed after"), ("nothing goes", "into the mouth"),
         ("count the small", "things twice"), ("the mirror: glasses", "on, never in the sun"), ("nothing from the", "tables of this book"), ("two numbers", "on the wall"))


def no(c, x, y, r=1.0):
    c.circle((x, y), r, color=RED, width=1.8)
    u = r * math.cos(math.pi / 4)
    c.segment((x - u, y + u), (x + u, y - u), color=RED, width=1.8)


def field(c, x0, y0, x1, y1, fill="white", width=1.2):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=EDGE, width=width, closed=True)


def person(c, x, y, k=1.0):
    c.circle((x, y + 0.42 * k), 0.29 * k, fill=SKIN, color=EDGE, width=1.2)
    c.path([(x - 0.2 * k, y + 0.1 * k), (x + 0.2 * k, y + 0.1 * k), (x + 0.32 * k, y - 0.43 * k), (x - 0.32 * k, y - 0.43 * k)], fill=CLOTH, color=EDGE, width=1.2, closed=True)
    for s in (-1, 1):
        c.segment((x + s * 0.13 * k, y - 0.43 * k), (x + s * 0.13 * k, y - 0.7 * k), color=EDGE, width=1.6)


def slip(c, x, y, turn=0.0, r=0.17, fill="#FDF6E3"):
    c.path([(x + r * 1.41 * math.cos(math.radians(turn + 45 + 90 * k)), y + r * 1.41 * math.sin(math.radians(turn + 45 + 90 * k))) for k in range(4)], fill=fill, color=EDGE, width=1.0, closed=True)


@figure("i3-00-safety-page", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Eight small pictures. A small child, crossed out. A large person and a smaller one behind a table. Scissors with round tips on a sheet of paper. A cup with slips of "
            "paper and beads, crossed out. Six small things in a row with the numbers 1 to 6. Safety glasses, and below them a mirror under a sun, crossed out. A bottle with a "
            "label, crossed out. A sheet with a line for the poison centre and a line for the emergency number.")
def eight(c):
    page(c, FULL, 2.9)
    at = [(1.72 + 3.34 * (i % 4), 4.75 - 3.7 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, RULES, strict=True):
        say(c, x, y - 0.22, a, size="small")
        say(c, x, y - 0.65, b, size="small")
    mid = [(x, y + 1.3) for x, y in at]

    x, y = mid[0]
    person(c, x, y)
    no(c, x, y)

    x, y = mid[1]
    person(c, x - 0.6, y + 0.3, 1.2)
    person(c, x + 0.55, y + 0.1, 0.85)
    c.path([(x - 1.12, y - 0.95), (x + 1.12, y - 0.95), (x + 1.12, y - 0.44), (x - 1.12, y - 0.44)], fill="white", color=None, closed=True)
    field(c, x - 1.3, y - 0.42, x + 1.3, y - 0.26, WOOD)
    for s in (-1, 1):
        c.segment((x + s * 1.1, y - 0.42), (x + s * 1.1, y - 0.95), color=EDGE, width=2.0)

    x, y = mid[2]
    field(c, x - 1.2, y - 0.75, x + 0.35, y + 0.75, "#FDF6E3")
    for s in (-1, 1):
        c.segment((x + 0.62, y + s * 0.27), (x - 0.55, y - s * 0.12), color=METAL, width=4.0)
        c.circle((x - 0.55, y - s * 0.12), 0.075, fill=METAL, color=METAL, width=0.6)
        c.circle((x + 0.88, y + s * 0.33), 0.26, color=OTHER, width=3.0)
    c.circle((x + 0.25, y), 0.07, fill="white", color=EDGE, width=1.0)

    x, y = mid[3]
    c.path([(x - 0.62, y + 0.25), (x - 0.5, y - 0.5), (x - 0.02, y - 0.5), (x + 0.1, y + 0.25)], fill="#BFD9EC", color=EDGE, width=1.3, closed=True)
    slip(c, x + 0.42, y - 0.35, 12)
    slip(c, x + 0.5, y + 0.12, 40)
    c.circle((x - 0.26, y + 0.5), 0.13, fill=tint(GIFT, 0.5), color=EDGE, width=1.0)
    no(c, x, y)

    x, y = mid[4]
    for k in range(6):
        u = x - 1.2 + 0.48 * k
        if k < 3:
            slip(c, u, y + 0.2, 8 * k)
        else:
            c.circle((u, y + 0.2), 0.18, fill=tint(GIFT, 0.5), color=EDGE, width=1.0)
        say(c, u, y - 0.35, str(k + 1), size="small")

    x, y = mid[5]
    for s in (-1, 1):
        c.rounded_rect(x - 0.55 + s * 0.42 - 0.34, y + 0.12, x - 0.55 + s * 0.42 + 0.34, y + 0.64, 0.17, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.4)
    c.segment((x - 0.63, y + 0.42), (x - 0.47, y + 0.42), color=EDGE, width=1.4)
    q = (x + 0.72, y - 0.2)
    c.circle((q[0] + 0.25, q[1] + 0.3), 0.17, fill="#F4C542", color="#B7791F", width=1.0)
    for k in range(8):
        d = (math.cos(k * math.pi / 4), math.sin(k * math.pi / 4))
        c.segment((q[0] + 0.25 + 0.23 * d[0], q[1] + 0.3 + 0.23 * d[1]), (q[0] + 0.25 + 0.34 * d[0], q[1] + 0.3 + 0.34 * d[1]), color="#B7791F", width=1.0)
    c.path([(q[0] - 0.5, q[1] - 0.3), (q[0] + 0.2, q[1] - 0.3), (q[0] + 0.35, q[1] - 0.1), (q[0] - 0.35, q[1] - 0.1)], fill="#DCE6EE", color=EDGE, width=1.2, closed=True)
    no(c, *q, 0.68)

    x, y = mid[6]
    c.path([(x - 0.42, y - 0.6), (x + 0.42, y - 0.6), (x + 0.42, y + 0.2), (x + 0.16, y + 0.42), (x + 0.16, y + 0.68), (x - 0.16, y + 0.68), (x - 0.16, y + 0.42), (x - 0.42, y + 0.2)],
           fill="#E8EDF2", color=EDGE, width=1.3, closed=True)
    field(c, x - 0.34, y - 0.38, x + 0.34, y + 0.06, "white", 0.8)
    say(c, x, y - 0.16, "M", size="small")
    no(c, x, y)

    x, y = mid[7]
    field(c, x - 1.15, y - 0.8, x + 1.15, y + 0.95)
    for dy, word in ((0.6, "poison centre"), (-0.22, "emergency")):
        say(c, x, y + dy, word, size="small")
        c.segment((x - 0.7, y + dy - 0.42), (x + 0.7, y + dy - 0.42), color="ink", width=0.9)
