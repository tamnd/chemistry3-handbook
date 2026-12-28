"""P10, Chapter 11: the figures of the search, of the people and of the summary. The heights of the bars in the portions are invented. The dates are those of
the page on the discovery in the encyclopedia. No figure shows a machine or a device."""

import math

from _p10_06 import person
from _p10_nls import BACK, BAD, BETA, FILL, FINE, FULL, GREY, INK, LABEL, MARK, RUST, TEAL, W, ball, card, figure, lines, np, page, rect, tint, way, words
from _p10_spt import BY_MASS, RACE, activity, outline
from chb.figlib import elements

SKIN = "#2B6CB0"
RADIUM = [1.75, 1.35, 0.95, 0.60, 0.35]        # invented: activity for each gram of barium, the mean is 1
assert abs(sum(RADIUM) / 5 - 1) < 1e-9


def cross(c, x, y, s=0.3, color=BAD, width=3.0):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=width, layer=LABEL)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=width, layer=LABEL)


def crystal(c, x, y, s, color=GREY, fill="#F1F5F9", layer=MARK):
    """A small flat crystal with one inner edge."""
    pts = [(-0.5, -0.2), (0.35, -0.3), (0.55, 0.12), (-0.25, 0.3)]
    c.polygon([(x + s * u, y + s * v) for u, v in pts], color=color, fill=fill, width=0.9, layer=layer)
    c.segment((x - 0.25 * s, y + 0.3 * s), (x + 0.02 * s, y - 0.25 * s), color=color, width=0.6, layer=layer)


def drop(c, x, y, scale, a, color=SKIN, fill=0.86, width=1.6):
    for part in outline(a)[0]:
        c.polygon([(x + scale * u, y + scale * v) for u, v in part], fill=tint(color, fill), color=color, width=width, layer=FILL)


def portions(c, x0, y0, wide, high, values, color, invented=True):
    """Five bars, one for each portion of crystals. The height 1 is high / 2."""
    step = wide / len(values)
    for i, v in enumerate(values):
        x = x0 + step * (i + 0.5)
        rect(c, x - 0.3 * step, y0, x + 0.3 * step, y0 + v * high / 2, color=color, fill=tint(color, 0.8), width=1.2)
    c.segment((x0, y0), (x0 + wide, y0), width=0.9)


@figure("p10-11-opening-goes-with-barium", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Two people stand at a table, each with a speech bubble. The left one says: the chemistry says it is barium. The right one says: the physics says that cannot be. On the table between them stand five small dishes with white crystals, and above each dish a bar of the same height, the activity of this portion.")
def opening(c):
    """P10, Chapter 11, fig:spt-opening."""
    page(c, FULL, 2.7)
    top = 1.75
    rect(c, 3.0, top - 0.16, 10.46, top, color=INK, fill="#E7D9C3", width=1.2)
    for x in (3.4, 10.06):
        c.segment((x, top - 0.16), (x, 0.35), color=INK, width=2.2)
    person(c, 1.7, 0.35, 3.7, colour=TEAL)
    person(c, 11.76, 0.35, 3.7, colour=RUST)
    for i in range(5):
        x = 4.3 + 1.21 * i
        c.path([(x - 0.5, top + 0.26), (x - 0.42, top + 0.02), (x + 0.42, top + 0.02), (x + 0.5, top + 0.26)], color="#64748B", width=1.6)
        for u, v in ((-0.2, 0.13), (0.14, 0.12), (-0.02, 0.24)):
            crystal(c, x + u, top + v, 0.3)
        rect(c, x - 0.26, top + 0.6, x + 0.26, top + 1.55, color=BETA, fill=tint(BETA, 0.75), width=1.1)
    words(c, W / 2, 0.85, "five portions of barium crystals", size=FINE, color=INK)
    words(c, W / 2, 3.75, "the same activity in each of them", size=FINE, color=BETA)
    for x0, x1, tip, texts, col in ((0.35, 6.1, 2.0, ("``It never leaves barium.", "Then it \\emph{is} barium.''"), TEAL), (7.36, 13.1, 11.4, ("``No nucleus jumps", "that far. It cannot be.''"), RUST)):
        c.rounded_rect(x0, 4.85, x1, 6.35, 0.2, color=col, width=1.2, fill="white", layer=FILL)
        c.polygon([(tip - 0.18, 4.87), (tip + 0.22, 4.87), (tip - 0.05 if tip < 6 else tip + 0.1, 4.4)], fill="white", color=None, layer=MARK)
        c.path([(tip - 0.18, 4.85), (tip - 0.05 if tip < 6 else tip + 0.1, 4.4), (tip + 0.22, 4.85)], color=col, width=1.2, layer=MARK)
        lines(c, (x0 + x1) / 2, 5.83, texts, pos="center")


@figure("p10-11-three-views-a-split", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three panels. Left, what the chemist sees: five dishes of crystals with bars of equal height. Middle, what the particles do: a drop with a waist becomes two pieces and three free neutrons. Right, what the masses say: a balance whose left pan, with uranium-235 and a neutron, 236.053 u, hangs lower than the right one with the pieces, 235.867 u.")
def three(c):
    """P10, Chapter 11, fig:spt-three-views."""
    page(c, FULL, 2.6)
    for i, t in enumerate(("what you see", "what the particles do", "what the masses say")):
        x = 0.2 + 4.42 * i
        card(c, x, 0.25, x + 4.22, 5.75)
        words(c, x + 2.11, 6.15, t)
    portions(c, 0.6, 2.2, 3.4, 2.6, [1.0] * 5, BETA)
    for i in range(5):
        x = 0.6 + 0.68 * (i + 0.5)
        for u, v in ((-0.12, 0.0), (0.1, 0.02), (0.0, 0.12)):
            crystal(c, x + u, 1.85 + v, 0.24)
    words(c, 2.31, 4.55, "activity", color=BETA, size=FINE)
    words(c, 2.31, 1.2, "five portions:")
    words(c, 2.31, 0.75, "it stays with barium")
    x = 6.73
    drop(c, x, 4.65, 0.75, 1.14)
    way(c, (x, 3.8), (x, 3.25), width=1.5)
    c.circle((x - 1.0, 2.45), 0.6, color=SKIN, fill=tint(SKIN, 0.86), width=1.6, layer=FILL)
    c.circle((x + 1.05, 2.45), 0.47, color=SKIN, fill=tint(SKIN, 0.86), width=1.6, layer=FILL)
    for u, v in ((-0.05, 2.95), (0.1, 2.45), (0.0, 1.95)):
        ball(c, x + u, v, 0.11, False)
    words(c, x, 1.2, "a drop parts, and some")
    words(c, x, 0.75, "neutrons fly free")
    x = 11.15
    c.segment((x, 2.0), (x, 5.0), width=2.2)
    c.segment((x - 0.6, 2.0), (x + 0.6, 2.0), width=2.6)
    c.segment((x - 1.1, 4.8), (x + 1.1, 5.2), width=2.0)
    for s, y, t, col in ((-1, 4.8, "before", RUST), (1, 5.2, "after", TEAL)):
        u = x + s * 1.1
        for q in (-0.55, 0.55):
            c.segment((u, y), (u + q, y - 1.35), color=GREY, width=0.8)
        c.path([(u - 0.65, y - 1.35), (u - 0.45, y - 1.5), (u + 0.45, y - 1.5), (u + 0.65, y - 1.35)], width=1.6)
        words(c, u, y - 1.15, t, color=col, size=FINE)
    words(c, x - 1.05, 1.5, "236.053 u", color=RUST, size=FINE)
    words(c, x + 1.05, 1.5, "235.867 u", color=TEAL, size=FINE)
    words(c, x, 0.75, "the pieces are lighter")


@figure("p10-11-what-they-looked-for", size=(FULL, 3.2), aspect="auto", kind="periodic-table",
        alt="The Periodic Table in the form of the 1930s, with thorium, protactinium and uranium below hafnium, tantalum and tungsten, and four places with question marks from 93 to 96 behind uranium. A yellow circle of light lies on uranium and its neighbours. The rest is grey. Barium, in the sixth row on the far left, has a red frame.")
def looked(c):
    """P10, Chapter 11, fig:spt-looked-for."""
    page(c, FULL, 3.2)
    s, x0, y1 = 0.71, 0.34, 7.7
    sym = {elements.element(q).number: q for q in elements.SYMBOLS}
    place = {}
    for z in range(1, 97):
        if 57 < z < 72 or z in (1, 2):
            continue
        for p, first in ((2, 3), (3, 11), (4, 19), (5, 37), (6, 55), (7, 87)):
            if z >= first:
                row, k = p, z - first
        col = k if row > 3 or k < 2 else k + 10
        if row == 6 and z >= 72:
            col = z - 72 + 3
        place[z] = (row, col)
    place[1], place[2] = (1, 0), (1, 17)
    lit = {z for z in place if 87 <= z <= 96}
    unknown = {43, 61, 85, 87}                    # not found, or not agreed on, in 1938
    cx, cy = x0 + s * (place[92][1] + 0.5), y1 - s * (place[92][0] - 0.5)
    c.circle((cx, cy), 2.05, color=None, fill="#FEF3C7", layer=BACK)
    c.circle((cx, cy), 1.25, color=None, fill="#FDE68A", layer=BACK)
    for z, (row, col) in place.items():
        x, y = x0 + s * col, y1 - s * row
        near = z in lit and z >= 88
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color=INK if near else "#CBD5E1", width=0.9 if near else 0.6, fill=None if near else "#F1F5F9", layer=FILL)
        if z > 92:
            words(c, x + s / 2, y + s / 2, "?", color=BAD)
        elif z not in unknown:
            words(c, x + s / 2, y + s / 2, sym[z], color=INK if near or z == 56 else GREY, size="small")
    row, col = place[56]
    x, y = x0 + s * col, y1 - s * row
    rect(c, x, y, x + s, y + s, color=BAD, width=2.2, layer=LABEL)
    words(c, x0 + s * 11.2, y1 - s * 6.5, "here everybody looked", pos="right", color="#92400E")
    way(c, (x0 + s * 11.1, y1 - s * 6.5), (x0 + s * 10.1, y1 - s * 6.5), color="#92400E", width=1.2)
    words(c, x0 + 0.6, 1.45, "barium, 36 places away: nobody looked here", pos="right", color=BAD)
    way(c, (x0 + 0.38, 1.65), (x + 0.02, y - 0.05), color=BAD, width=1.2, layer=LABEL)
    words(c, W / 2, 0.75, "The rare earths, 58 to 71, are left out. Empty places: not known then.", size=FINE, color=GREY)


@figure("p10-11-follows-to-the-end", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs with five bars each, the activity for each gram of barium in the first to the fifth portion of crystals. Left, known radium: the bars fall from 1.75 to 0.35. Right, the new activity: all five have the height 1. A dashed line marks an even spread. The heights are invented.")
def follows(c):
    """P10, Chapter 11, fig:spt-follows."""
    page(c, FULL, 2.6)
    for x0, v, t, col in ((0.9, RADIUM, "known radium", RUST), (7.5, [1.0] * 5, "the new activity", BETA)):
        portions(c, x0, 1.55, 5.2, 3.7, v, col)
        c.segment((x0, 1.55 + 1.85), (x0 + 5.2, 1.55 + 1.85), color=GREY, width=1.0, dash="dashed")
        words(c, x0 + 2.6, 5.85, t, color=col)
        for i in range(5):
            words(c, x0 + 1.04 * (i + 0.5), 1.22, str(i + 1), size=FINE)
    words(c, 6.05, 3.62, "even", size=FINE, color=GREY, pos="left")
    words(c, 3.5, 0.75, "portion of crystals")
    words(c, 10.1, 0.75, "portion of crystals")
    words(c, W / 2, 0.25, "Height: activity for each gram of barium. A scheme with invented heights.", size=FINE, color=GREY)


@figure("p10-11-check-radium-or-barium", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table with five tests. Forms a salt that hardly dissolves: radium yes, barium yes. Charge of the ion: 2+ and 2+. Goes with added barium: yes and yes. Crystals in several portions: radium has more in the first ones, barium the same in all. Atomic weight, for an amount that can be weighed: 226 and 137.")
def tests(c):
    """P10, Chapter 11, fig:spt-check-radium."""
    page(c, FULL, 2.7)
    cols = (0.3, 7.1, 10.2, 13.16)
    rows = (("Forms a salt that hardly dissolves", "yes", "yes"), ("Charge of the ion", "2+", "2+"), ("Goes with added barium", "yes", "yes"),
            ("Crystals in several portions", None, None), ("Atomic weight (needs a weighable amount)", "226", "137"))
    y = 6.05
    words(c, cols[0] + 0.15, y, r"\textbf{Test}", pos="right")
    words(c, (cols[1] + cols[2]) / 2, y, r"\textbf{Radium}", color=RUST)
    words(c, (cols[2] + cols[3]) / 2, y, r"\textbf{Barium}", color=TEAL)
    y -= 0.4
    c.segment((cols[0], y), (cols[3], y), width=1.2)
    for i, (t, a, b) in enumerate(rows):
        h = 1.35 if a is None else 0.88
        words(c, cols[0] + 0.15, y - h / 2, f"{i + 1} \\quad {t}", pos="right")
        if a is None:
            for x, v, col in ((cols[1], RADIUM, RUST), (cols[2], [1.0] * 5, TEAL)):
                portions(c, x + 0.75, y - h + 0.15, 1.55, 1.15, v, col)
        else:
            words(c, (cols[1] + cols[2]) / 2, y - h / 2, a)
            words(c, (cols[2] + cols[3]) / 2, y - h / 2, b)
        y -= h
        c.segment((cols[0], y), (cols[3], y), color="#CBD5E1" if i < 4 else INK, width=0.7 if i < 4 else 1.2)


@figure("p10-11-sentence-of-1939", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="A time line in two rows. 1934: Rome, new activities from uranium and neutrons. September 1934: Noddack asks for all elements. 1935 to 1938: search near uranium. December 1938: the activity stays with barium. 22 December 1938: the paper is sent. 6 January 1939: the paper is printed. 13 January: Frisch sees the large pulses. 11 February: the word fission in print.")
def sentence(c):
    """P10, Chapter 11, fig:spt-sentence."""
    page(c, FULL, 2.7)
    rows = ((5.0, ((1.75, "1934", ("Rome: new activities", "from uranium"), GREY), (5.05, "September 1934", ("Noddack: test", "all elements"), GREY),
                   (8.4, "1935 to 1938", ("everybody looks", "near uranium"), GREY), (11.7, "December 1938", ("it stays", "with barium"), TEAL))),
            (1.75, ((1.75, "22 December", ("the paper", "is sent"), TEAL), (5.05, "6 January 1939", ("the paper", "is printed"), TEAL),
                   (8.4, "13 January", ("Frisch sees", "the large pulses"), RUST), (11.7, "11 February", ("the word ``fission''", "is in print"), RUST))))
    for y, marks in rows:
        c.segment((0.3, y), (13.1, y), width=1.4)
        for x, t, what, col in marks:
            c.circle((x, y), 0.13, color=col, fill="white", width=2.0, layer=MARK)
            words(c, x, y + 0.5, t, color=col)
            lines(c, x, y - 0.5, what, pos="center", step=0.45)
    c.path([(13.1, 5.0), (13.3, 5.0), (13.3, 3.1), (0.15, 3.1), (0.15, 1.75), (0.3, 1.75)], color=GREY, width=1.0, dash="dashed")
    words(c, 0.3, 6.35, "four years", pos="right", color=GREY)
    words(c, 0.3, 2.77, "eight weeks", pos="right", color=GREY)


@figure("p10-11-letter-and-prize", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="A line of time from July 1938 to 1945. Above it, Berlin: December 1938, Hahn and Strassmann test the crystals; 6 January 1939, their paper; 1945, the prize for Hahn. Below it, Sweden and Copenhagen: July 1938, Meitner flees; Christmas 1938, Meitner and Frisch compute; 11 February 1939, their paper; 1945, Meitner and Frisch are not named. An arrow for the letter of 19 December leads from Berlin to Sweden.")
def prize(c):
    """P10, Chapter 11, fig:spt-letter-prize."""
    page(c, FULL, 2.6)
    y = 3.3
    c.segment((0.3, y), (9.75, y), width=1.6)
    c.segment((10.25, y), (13.1, y), width=1.6)
    for x in (9.8, 10.05):
        c.segment((x - 0.08, y - 0.2), (x + 0.12, y + 0.2), width=1.2)
    words(c, 0.3, 6.1, "Berlin", pos="right", color=TEAL)
    words(c, 0.3, 0.35, "Sweden and Copenhagen", pos="right", color=RUST)
    up = ((3.7, "December 1938", ("Hahn and Strassmann", "test the crystals")), (7.9, "6 January 1939", ("their paper", "is printed")), (11.7, "November 1945", ("the prize goes", "to Hahn alone")))
    down = ((1.4, "July 1938", ("Meitner", "has to flee")), (5.35, "Christmas 1938", ("Meitner and Frisch", "compute it")), (8.6, "11 February 1939", ("their paper", "is printed")), (11.7, "November 1945", ("Meitner and Frisch", "are not named")))
    for x, t, what in up:
        c.circle((x, y), 0.12, color=TEAL, fill="white", width=2.0, layer=MARK)
        c.segment((x, y + 0.14), (x, y + 0.6), color=TEAL, width=0.9)
        words(c, x, y + 2.0, t, color=TEAL)
        lines(c, x, y + 1.5, what, pos="center", step=0.45)
    for x, t, what in down:
        c.circle((x, y), 0.12, color=RUST, fill="white", width=2.0, layer=MARK)
        c.segment((x, y - 0.14), (x, y - 0.6), color=RUST, width=0.9)
        words(c, x, y - 0.95, t, color=RUST)
        lines(c, x, y - 1.42, [w for w in what], pos="center", step=0.45)
    way(c, (4.05, y + 0.62), (5.05, y - 0.62), color=INK, width=1.6)
    words(c, 5.1, y + 0.42, "a letter,", pos="right", size=FINE)
    words(c, 5.55, y - 0.32, "19 December", pos="right", size=FINE)


@figure("p10-11-error-hard-hit", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left, with a red cross: a hammer comes down on a nut that breaks. Right: a small neutron has joined a large drop, and dashed lines show how the drop swings long and round.")
def error(c):
    """P10, Chapter 11, fig:spt-error."""
    page(c, FULL, 2.4)
    card(c, 0.25, 0.3, 6.55, 5.85)
    card(c, 6.9, 0.3, 13.2, 5.85)
    # the hammer: a handle and a head, turned
    a = math.radians(-28)

    def turned(u, v, x=3.35, y=4.0):
        return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)

    c.polygon([turned(-2.5, -0.09), turned(0, -0.09), turned(0, 0.09), turned(-2.5, 0.09)], fill="#D6B58A", color=INK, width=1.0)
    c.polygon([turned(-0.3, -0.85), turned(0.35, -0.85), turned(0.35, 0.65), turned(-0.3, 0.65)], fill="#9AA5B1", color=INK, width=1.2, layer=MARK)
    c.segment((0.9, 1.55), (5.9, 1.55), color=GREY, width=1.2)
    for s in (-1, 1):
        x, y = 3.0 + 0.42 * s, 2.07
        t = np.linspace(math.pi / 2, 3 * math.pi / 2, 30) if s < 0 else np.linspace(-math.pi / 2, math.pi / 2, 30)
        c.polygon([(x + 0.5 * math.cos(q), y + 0.5 * math.sin(q)) for q in t], fill="#C08A4E", color=INK, width=1.1)
    for p, q in (((2.0, 2.75), (1.6, 3.1)), ((4.0, 2.55), (4.45, 2.75))):
        c.segment(p, q, color=INK, width=1.2)
    cross(c, 5.75, 5.1, 0.32)
    words(c, 3.4, 0.9, "a hard hit breaks it")
    x, y = 10.05, 3.45
    for p, q, dash in ((1.5, 1.5, "solid"), (1.95, 1.15, "dashed"), (1.18, 1.85, "dashed")):
        c.polygon([(x + p * math.cos(t), y + q * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 121)[:-1]], fill=tint(SKIN, 0.86) if dash == "solid" else None,
                  color=SKIN if dash == "solid" else GREY, width=1.6 if dash == "solid" else 1.0, dash=dash, layer=FILL if dash == "solid" else LABEL)
    ball(c, x + 0.35, y + 0.2, 0.16, False)
    way(c, (x + 2.1, y + 1.55), (x + 0.55, y + 0.35), color=INK, width=1.0)
    words(c, x, 0.9, "a guest joins, and the drop swings")


@figure("p10-11-summary-drop-humps-chains", size=(FULL, 2.6), aspect="auto", kind="map",
        alt="Four cards joined by arrows. Evidence: five bars of equal height, it stays with barium. Energy: a drop with a waist, about 200 MeV for one split. Yields: a curve with two humps, near 95 and 139. Chains: three curves that fall one after the other, the slowest step leads.")
def summary(c):
    """P10, Chapter 11, fig:spt-summary."""
    page(c, FULL, 2.6)
    wide, gap = 2.95, 0.42
    texts = (("Evidence", ("it stays", "with barium"), BETA), ("Energy", ("about 200 MeV", "for one split"), SKIN), ("Yields", ("two humps,", "near 95 and 139"), TEAL), ("Chains", ("who leads", "at which time"), RUST))
    for i, (t, what, col) in enumerate(texts):
        x = 0.2 + (wide + gap) * i
        card(c, x, 0.3, x + wide, 6.2, color=col, width=1.2)
        words(c, x + wide / 2, 5.75, r"\textbf{" + t + "}", color=col)
        lines(c, x + wide / 2, 1.35, what, pos="center", step=0.48)
        if i < 3:
            way(c, (x + wide + 0.04, 3.3), (x + wide + gap - 0.04, 3.3), width=1.6)
        a, b = x + 0.3, x + wide - 0.3
        if i == 0:
            portions(c, a, 2.4, b - a, 4.0, [1.0] * 5, col)
        if i == 1:
            drop(c, x + wide / 2, 3.6, 0.78, 1.14)
        if i == 2:
            ms = range(76, 160)
            c.path([(a + (m - 76) / 84 * (b - a), 2.4 + 2.5 * BY_MASS[m] / 8) for m in ms], color=col, width=1.6)
            c.segment((a, 2.4), (b, 2.4), width=0.9)
        if i == 3:
            q = np.linspace(4.0, 9.8, 200)
            for k, h in ((0, RACE["Mo"]), (4, RACE["Ce"]), (5, RACE["Cs"])):
                v = np.log10(np.maximum(activity(k, 10**q), 1e-9))
                on = v >= 0
                c.path([(a + (u - 4) / 5.8 * (b - a), 2.4 + 2.5 * w / 5.4) for u, w in zip(q[on], v[on], strict=True)], color=h, width=1.6)
            c.segment((a, 2.4), (b, 2.4), width=0.9)

