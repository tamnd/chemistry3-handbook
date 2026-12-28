"""P9, Chapter 1: the drawings. Page and box, leaf and chair, the crowd with one star, the glass with a dye, packets as boxes, the bowl of rice."""

import random

from _p9_mea import (
    BACK,
    BAD,
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    PALE,
    STAR,
    K,
    ball,
    card,
    figure,
    hue,
    lines,
    math,
    page,
    photon,
    sheet,
    star,
    sun,
    tint,
    wavy,
    way,
    words,
)

COLOURS = "real"                         # yellow paper, a green leaf and light in its colours

YELLOW, WHITE = "#EBD692", "#FAFAF7"


@figure("p9-01-opening-two-newspapers", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A shelf at a window. On the left a page of newspaper in the light of the window, and it is yellow. On the right a closed cardboard box, drawn open at the front, with a page in it that is still pale.")
def opening(c):
    """P9, Chapter 1, fig:mea-opening."""
    page(c, FULL, 2.3)
    c.segment((0.3, 1.0), (13.3, 1.0), color="#8A6A3B", width=4.0)
    # the window
    c.polygon([(0.5, 1.9), (2.7, 1.9), (2.7, 5.5), (0.5, 5.5)], fill=tint("#7DB7E8", 0.65), color=INK, width=1.6)
    c.segment((1.6, 1.9), (1.6, 5.5), color=INK, width=1.2)
    c.segment((0.5, 3.7), (2.7, 3.7), color=INK, width=1.2)
    for y in (4.9, 4.0, 3.1):
        photon(c, (2.9, y), (4.2, y - 0.75), 450, 1.6)
    sheet(c, 4.5, 1.15, 6.7, 4.0, paper=YELLOW)
    words(c, 5.6, 4.5, "at the window")
    words(c, 5.6, 0.4, "yellow", color="#7A5C00")
    # the box
    c.polygon([(8.6, 1.1), (12.4, 1.1), (12.4, 4.4), (8.6, 4.4)], fill="#C9A26B", color=INK, width=1.3, layer=BACK)
    c.polygon([(8.9, 1.3), (12.1, 1.3), (12.1, 4.15), (8.9, 4.15)], fill="#4B4B4B", color=INK, width=0.8, layer=BACK)
    sheet(c, 9.6, 1.35, 11.5, 3.8, paper=WHITE)
    words(c, 10.5, 4.85, "in a closed box (cut open here)")
    words(c, 10.5, 0.4, "pale")
    words(c, 7.65, 5.5, "same room, same warmth")


@figure("p9-01-three-views-first-photon", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Left: a yellow page of newspaper. Middle: two rings of carbon that a short chain with an oxygen atom joins, a sketch of a piece of lignin. Right: two levels with one straight arrow up between them, marked photon.")
def views(c):
    """P9, Chapter 1, fig:mea-three-views."""
    page(c, FULL, 2.4)
    sheet(c, 0.7, 1.4, 3.1, 5.2, paper=YELLOW)
    words(c, 1.9, 0.5, "a page of ground wood")

    def ring(x, y, r=0.62):
        p = [(x + r * math.cos(math.pi / 6 + k * math.pi / 3), y + r * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        c.path(p, closed=True, color=INK, width=1.3)
        q = [(x + 0.76 * (u - x), y + 0.76 * (v - y)) for u, v in p]
        for k in (0, 2, 4):
            c.segment(q[k], q[(k + 1) % 6], color=INK, width=1.1)
        return p

    a, b = ring(5.3, 3.9), ring(8.1, 2.6)
    c.path([a[5], (6.45, 3.25), (6.95, 3.75), (7.3, 3.55)], color=INK, width=1.3)
    words(c, 7.5, 3.42, "O")
    c.segment((7.56, 3.2), b[2], color=INK, width=1.3)
    c.segment((6.45, 3.25), (6.45, 2.75), color=INK, width=1.3)
    words(c, 6.45, 2.5, "OH")
    c.segment(a[3], (4.45, 3.35), color=INK, width=1.3)
    words(c, 4.3, 3.1, "O")
    c.segment(b[0], (8.95, 3.15), color=INK, width=1.3)
    words(c, 9.15, 3.3, "O")
    words(c, 6.7, 5.2, "a sketch", color=GREY)
    words(c, 6.7, 0.5, "a piece of lignin")
    c.segment((10.6, 1.6), (13.0, 1.6), color=INK, width=2.0)
    c.segment((10.6, 4.7), (13.0, 4.7), color=INK, width=2.0)
    photon(c, (11.8, 1.65), (11.8, 4.6), 380, 2.2)
    words(c, 11.65, 3.2, "a photon", pos="left", color=hue(380))
    words(c, 11.8, 5.15, "excited, $\\mathrm{A}^*$", color=STAR)
    words(c, 11.8, 0.5, "one step up")


@figure("p9-01-things-light-does", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four cards: a green leaf with the word sugar, an eye with the word sight, a cracked garden chair with the word damage, and a strip of film with the word picture.")
def things(c):
    """P9, Chapter 1, fig:mea-things."""
    page(c, FULL, 2.2)
    for k, (name, what) in enumerate((("a leaf", "sugar"), ("an eye", "sight"), ("a plastic chair", "damage"), ("old film", "a picture"))):
        x = 0.25 + 3.35 * k
        card(c, x, 0.9, x + 3.05, 5.2, color=GREY, fill="#FBFBFC")
        photon(c, (x + 0.25, 4.95), (x + 0.7, 4.35), 450, 1.7)
        words(c, x + 1.52, 1.35, "\\textbf{" + name + "}")
        words(c, x + 1.52, 0.4, what, color=DONE)
    # leaf
    x, y = 1.85, 3.0
    top = [(x - 1.05 + 2.1 * t, y + 0.62 * math.sin(math.pi * t) ** 0.8) for t in [k / 30 for k in range(31)]]
    low = [(x + 1.05 - 2.1 * t, y - 0.62 * math.sin(math.pi * t) ** 0.8) for t in [k / 30 for k in range(31)]]
    c.polygon(top + low, fill="#6FAE5B", color="#2F6B2A", width=1.1)
    c.segment((x - 1.25, y), (x + 1.0, y), color="#2F6B2A", width=1.1)
    for u in (-0.5, 0.0, 0.5):
        c.segment((x + u, y), (x + u + 0.3, y + 0.32), color="#2F6B2A", width=0.8)
        c.segment((x + u, y), (x + u + 0.3, y - 0.32), color="#2F6B2A", width=0.8)
    # eye
    x = 5.2
    lid = [(x - 1.05 + 2.1 * k / 30, y + 0.55 * math.sin(math.pi * k / 30)) for k in range(31)]
    lid += [(x + 1.05 - 2.1 * k / 30, y - 0.55 * math.sin(math.pi * k / 30)) for k in range(31)]
    c.polygon(lid, fill="white", color=INK, width=1.3)
    c.circle((x, y), 0.45, color=INK, fill="#8AB4D8", width=0.9)
    c.circle((x, y), 0.2, color=INK, fill=INK, width=0.5)
    # chair
    x = 8.5
    c.polygon([(x - 0.65, 2.75), (x + 0.6, 2.75), (x + 0.6, 2.95), (x - 0.65, 2.95)], fill="#DCE3E8", color=INK, width=1.0)
    c.polygon([(x - 0.65, 2.95), (x - 0.47, 2.95), (x - 0.67, 4.2), (x - 0.85, 4.2)], fill="#DCE3E8", color=INK, width=1.0)
    for u in (-0.55, 0.5):
        c.segment((x + u, 2.75), (x + u + (0.08 if u > 0 else -0.08), 1.8), color=INK, width=2.0)
    c.path([(x - 0.1, 2.95), (x + 0.03, 2.86), (x - 0.03, 2.82), (x + 0.1, 2.75)], color=BAD, width=1.2)
    c.path([(x - 0.78, 3.75), (x - 0.67, 3.68), (x - 0.72, 3.6), (x - 0.58, 3.5)], color=BAD, width=1.2)
    # film
    x = 11.85
    c.polygon([(x - 1.0, 2.2), (x + 1.0, 2.2), (x + 1.0, 3.8), (x - 1.0, 3.8)], fill="#3B3B3B", color=INK, width=0.9)
    for u in (-0.85, -0.51, -0.17, 0.17, 0.51, 0.85):
        for v in (2.33, 3.67):
            c.polygon([(x + u - 0.08, v - 0.06), (x + u + 0.08, v - 0.06), (x + u + 0.08, v + 0.06), (x + u - 0.08, v + 0.06)], fill="white", color=None)
    c.polygon([(x - 0.8, 2.5), (x + 0.8, 2.5), (x + 0.8, 3.5), (x - 0.8, 3.5)], fill="#B9BCC0", color=None)
    c.polygon([(x - 0.8, 2.5), (x + 0.8, 2.5), (x + 0.25, 3.15), (x - 0.1, 2.85), (x - 0.4, 3.25)], fill="#5A5D61", color=None)
    c.circle((x + 0.5, 3.25), 0.12, color=None, fill="white")


@figure("p9-01-paying-is-not-enough", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Above, an arrow of light of 340 nanometres goes through a zigzag chain of carbon and leaves on the other side. Below, a green arrow goes through a glass of water and leaves on the other side.")
def paying(c):
    """P9, Chapter 1, fig:mea-paying."""
    page(c, FULL, 2.4)
    y = 4.5
    c.path([(5.2 + 0.4 * k, y + (0.2 if k % 2 else -0.2)) for k in range(9)], color=INK, width=1.8)
    photon(c, (1.0, y), (4.8, y), 340, 2.4)
    photon(c, (8.9, y), (12.7, y), 340, 2.4)
    words(c, 2.8, y + 0.5, "340 nm: 352 kJ/mol", color=hue(340))
    words(c, 6.8, y + 0.75, "a C-C bond costs 331")
    words(c, 10.8, y + 0.5, "all of it is still there", color=hue(340))
    y = 1.6
    c.polygon([(5.5, 0.6), (8.1, 0.6), (8.1, 2.7), (5.5, 2.7)], fill=tint("#7DB7E8", 0.7), color=None)
    c.path([(5.5, 3.0), (5.5, 0.6), (8.1, 0.6), (8.1, 3.0)], color=INK, width=1.5)
    photon(c, (1.0, y), (5.3, y), 530, 2.4)
    photon(c, (8.3, y), (12.7, y), 530, 2.4)
    words(c, 2.8, y + 0.5, "green light", color=hue(530))
    words(c, 6.8, y, "water")
    words(c, 10.8, y + 0.5, "all of it is still there", color=hue(530))


@figure("p9-01-one-molecule-in-a-cold-crowd", size=(FULL, 2.4), aspect="auto", kind="particles",
        alt="About sixty grey molecules with short lines for their motion. One in the middle is orange, larger and has a star. A note says 107 R T in one, and three R T in each of the others.")
def crowd(c):
    """P9, Chapter 1, fig:mea-crowd. The moving form is interactive/one-molecule-in-a-cold-crowd."""
    page(c, FULL, 2.4)
    rnd = random.Random(4)
    for i in range(12):
        for j in range(6):
            x, y = 0.55 + 0.76 * i + 0.38 * (j % 2) + rnd.uniform(-0.1, 0.1), 0.6 + 0.93 * j + rnd.uniform(-0.12, 0.12)
            if (i, j) == (6, 3):
                hot = (x, y)
                continue
            t = rnd.uniform(0, 2 * math.pi)
            ball(c, x, y, 0.17)
            c.segment((x + 0.2 * math.cos(t), y + 0.2 * math.sin(t)), (x + 0.33 * math.cos(t), y + 0.33 * math.sin(t)), color=GREY, width=0.9)
    ball(c, *hot, 0.33, excited=True)
    c.segment((hot[0] + 0.35, hot[1] + 0.1), (10.1, 4.35), color=STAR, width=1.0)
    lines(c, 10.2, 4.6, ["\\textbf{one of them:}", "107 $RT$ more"], color=STAR)
    lines(c, 10.2, 2.6, ["\\textbf{all the others:}", "a few $RT$ each"], color=INK)
    words(c, 10.2, 1.1, "The water stays cold.", pos="right")


@figure("p9-01-stair-or-lift", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left: a stair of small steps with arrows up and down and an open door low on the stair, marked the easiest way out. Right: one tall straight arrow from the ground to a high level, past three doors.")
def stair(c):
    """P9, Chapter 1, fig:mea-stair."""
    page(c, FULL, 2.6)
    n, w, h = 9, 0.58, 0.44
    pts = [(0.5, 0.9)]
    for k in range(n):
        x, y = 0.5 + w * (k + 1), 0.9 + h * k
        pts += [(x, y), (x, y + h)]
    c.path(pts, color=INK, width=1.4)
    for k in range(3):
        x, y = 0.5 + w * (k + 0.55), 0.98 + h * k
        way(c, (x, y), (x + 0.45, y + 0.62), color=HEAT, width=1.3)
    way(c, (3.0, 2.95), (2.45, 2.45), color=HEAT, width=1.3)
    # the low door
    c.polygon([(2.95, 0.95), (3.75, 0.95), (3.75, 2.15), (2.95, 2.15)], fill=tint(DONE, 0.75), color=DONE, width=1.3)
    way(c, (3.4, 1.5), (4.7, 1.5), color=DONE, width=1.8)
    words(c, 4.8, 1.5, "first way out", pos="right", color=DONE)
    words(c, 3.2, 5.7, "warmth: many small kicks", color=GREY)
    words(c, 3.2, 0.35, "it leaves where it is easiest")
    c.segment((7.35, 0.4), (7.35, 6.0), color=PALE, width=0.9)
    c.segment((8.2, 0.9), (11.2, 0.9), color=INK, width=2.0)
    c.segment((8.2, 5.0), (11.2, 5.0), color=INK, width=2.0)
    photon(c, (9.4, 0.95), (9.4, 4.9), 450, 2.6)
    words(c, 9.7, 5.7, "light: one packet", color=GLOW)
    for y in (1.5, 2.6, 3.7):
        c.polygon([(10.4, y), (10.9, y), (10.9, y + 0.75), (10.4, y + 0.75)], fill="#F3F4F6", color=GREY, width=0.9)
    words(c, 11.15, 3.0, "passed by", pos="right", color=GREY)
    way(c, (11.25, 5.0), (12.3, 5.0), color=DONE, width=1.8)
    words(c, 12.35, 5.0, "new ways", pos="right", color=DONE)
    words(c, 9.7, 0.35, "it starts from a new place")


@figure("p9-01-only-what-is-taken", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three beams enter a glass with a yellow solution from the left, each with a hundred photons. Of the blue beam 5 leave, of the green beam 60, and of the red beam 100.")
def taken(c):
    """P9, Chapter 1, fig:mea-only-taken."""
    page(c, FULL, 2.6)
    c.polygon([(5.2, 0.7), (8.0, 0.7), (8.0, 5.4), (5.2, 5.4)], fill="#F4E08A", color=None)
    c.path([(5.2, 5.8), (5.2, 0.7), (8.0, 0.7), (8.0, 5.8)], color=INK, width=1.6)
    words(c, 6.6, 6.1, "yellow dye")
    words(c, 2.4, 6.1, "arrives")
    words(c, 9.9, 6.1, "leaves")
    words(c, 12.3, 6.1, "stays")
    for y, nm, name, out in ((4.6, 450, "blue", 5), (3.05, 530, "green", 60), (1.5, 650, "red", 100)):
        photon(c, (1.7, y), (5.0, y), nm, 5.0)
        words(c, 1.5, y, name + ", 100", pos="left", color=hue(nm))
        c.segment((5.2, y), (5.6 if out == 5 else 8.0, y), color=hue(nm), width=5.0 if out > 60 else 3.0)
        photon(c, (8.2, y), (10.4, y), nm, {5: 0.7, 60: 3.0, 100: 5.0}[out])
        words(c, 10.7, y, str(out), pos="right", color=hue(nm))
        words(c, 12.3, y, "\\textbf{" + str(100 - out) + "}", color=INK)


@figure("p9-01-one-photon-one-molecule", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Two rows with thirty molecules each. Above, ten blue photons came and ten molecules have a star. Below, ten red photons came and again ten molecules have a star.")
def one_one(c):
    """P9, Chapter 1, fig:mea-one-one. The moving form is interactive/one-photon-one-molecule."""
    page(c, FULL, 2.1)
    rnd = random.Random(7)
    for y0, nm, name, e in ((3.1, 450, "ten blue photons", "266"), (0.6, 650, "ten red photons", "184")):
        hit = set(rnd.sample(range(30), 10))
        for k in range(30):
            ball(c, 4.4 + 0.52 * (k % 10), y0 + 0.58 * (k // 10), 0.2, excited=k in hit)
        for j in range(10):
            photon(c, (0.5 + 0.62 * (j % 5), y0 + 0.95 - 0.55 * (j // 5)), (1.0 + 0.62 * (j % 5), y0 + 0.95 - 0.55 * (j // 5)), nm, 2.0)
        words(c, 2.1, y0 + 1.5, name, color=hue(nm))
        lines(c, 9.9, y0 + 0.85, ["\\textbf{ten stars}", e + " kJ/mol in each"], color=STAR)


@figure("p9-01-number-and-size", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Two rows of the same total length. The upper one has eight wide blue boxes, the lower one has twelve narrower red boxes.")
def number_size(c):
    """P9, Chapter 1, fig:mea-number-size: 8 boxes of K/467 and 12 boxes of K/700 have the same length."""
    page(c, FULL, 1.9)
    x0, x1 = 0.4, 9.6
    for y, nm, n in ((2.8, 467, 8), (1.0, 700, 12)):
        w = (x1 - x0) / n
        for k in range(n):
            card(c, x0 + k * w + 0.03, y, x0 + (k + 1) * w - 0.03, y + 0.95, color=hue(nm), fill=tint(hue(nm), 0.72), width=1.1, r=0.08)
        lines(c, 9.95, y + 0.72, [f"\\textbf{{{n} photons}}", f"{nm} nm, {K / nm:.0f} kJ/mol"], color=hue(nm))
    way(c, (x0, 0.45), (x1, 0.45), color=INK, width=1.0, both=True)
    words(c, 11.0, 0.45, "the same energy")
    words(c, 5.0, 4.3, "one box is one photon", color=GREY)


@figure("p9-01-sun-on-a-table", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A square metre of a table under the Sun. Two arrows come down. One is marked visible, 430 watts, 2.0 millimoles in a second. The thinner one is marked near ultraviolet, 46 watts, 0.14 millimoles in a second.")
def sun_table(c):
    """P9, Chapter 1, fig:mea-sun-table. The numbers are sums over the standard spectrum ASTM G173, see the text."""
    page(c, FULL, 2.5)
    c.polygon([(3.2, 0.9), (8.2, 0.9), (9.4, 2.3), (4.4, 2.3)], fill=tint("#B8864B", 0.55), color=INK, width=1.3)
    words(c, 6.3, 1.6, "one square metre")
    c.segment((3.2, 0.9), (3.2, 0.3), color=INK, width=2.0)
    c.segment((8.2, 0.9), (8.2, 0.3), color=INK, width=2.0)
    sun(c, 6.4, 5.6, 0.4)
    way(c, (5.6, 5.0), (5.6, 2.4), color="#A16207", width=6.0)
    way(c, (7.4, 5.0), (7.4, 2.4), color=hue(370), width=1.6)
    lines(c, 5.0, 4.6, ["\\textbf{visible}", "430 W", "2.0 mmol in a second"], pos="left", color="#7A4B00")
    lines(c, 7.9, 4.6, ["\\textbf{near ultraviolet}", "46 W", "0.14 mmol in a second"], color=hue(370))
    lines(c, 10.1, 2.0, ["clear sky,", "standard spectrum,", "a tilted surface"], color=GREY)


@figure("p9-01-bowl-and-photons", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="From left to right: a card with at least 17 moles of photons, an arrow to a card with 2.1 moles of carbon in starch, an arrow to a bowl of 184 grams of cooked rice with 1000 kilojoules.")
def bowl(c):
    """P9, Chapter 1, fig:mea-bowl."""
    page(c, FULL, 2.0)
    card(c, 0.3, 1.4, 4.0, 3.8, color="#A16207", fill=tint("#F2B705", 0.8), width=1.3)
    lines(c, 2.15, 3.1, ["\\textbf{17 mol}", "of photons,", "at least"], pos="center")
    way(c, (4.15, 2.6), (5.35, 2.6), color=INK, width=1.6)
    words(c, 4.75, 3.1, r"$\div 8$")
    card(c, 5.5, 1.4, 8.9, 3.8, color=DONE, fill=tint(DONE, 0.85), width=1.3)
    lines(c, 7.2, 3.1, ["\\textbf{2.1 mol}", "of carbon", "in starch"], pos="center")
    way(c, (9.05, 2.6), (10.1, 2.6), color=INK, width=1.6)
    arc = [(11.75 + 1.4 * math.cos(math.pi + math.pi * k / 30), 2.6 + 1.25 * math.sin(math.pi + math.pi * k / 30)) for k in range(31)]
    c.polygon(arc, fill="#5B8DB8", color=INK, width=1.2)
    heap = [(11.75 + 1.3 * math.cos(math.pi * k / 30), 2.6 + 0.75 * math.sin(math.pi * k / 30)) for k in range(31)]
    c.polygon(heap, fill="#FBFAF4", color=INK, width=1.1)
    rnd = random.Random(2)
    for _ in range(26):
        t, r = rnd.uniform(0.15, 0.85) * math.pi, rnd.uniform(0.2, 0.85)
        x, y, a = 11.75 + 1.2 * r * math.cos(t), 2.65 + 0.68 * r * math.sin(t), rnd.uniform(0, math.pi)
        c.segment((x, y), (x + 0.11 * math.cos(a), y + 0.11 * math.sin(a) * 0.6), color="#B9B39A", width=1.2)
    words(c, 11.75, 3.85, "1000 kJ")
    words(c, 11.75, 0.8, "184 g of cooked rice")
    words(c, 6.7, 0.5, "The leaf kept 480 kJ in each mole of carbon.", color=GREY, pos="center")
    words(c, 6.7, 4.5, "all the losses on a field come on top", color=GREY)


@figure("p9-01-error-light-is-gentle-heat", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left: a warm dark room at 30 degrees with a page that stays pale. Right: a cold room at 5 degrees with a bright window and a page that turns yellow.")
def gentle(c):
    """P9, Chapter 1, fig:mea-gentle-heat."""
    page(c, FULL, 2.2)
    c.polygon([(0.3, 1.0), (6.4, 1.0), (6.4, 5.0), (0.3, 5.0)], fill="#5A5F66", color=INK, width=1.2, layer=BACK)
    sheet(c, 3.7, 1.4, 5.6, 4.0, paper=WHITE)
    for x in (0.8, 1.2, 1.6, 2.0, 2.4):
        c.segment((x, 1.4), (x, 2.7), color="#E5E7EB", width=4.0)
    for x in (1.0, 1.6, 2.2):
        wavy(c, (x, 2.95), (x, 4.1), color="#F3D9C4", amp=0.08, turns=2)
    words(c, 3.3, 0.45, "warm and dark: 30 °C, still pale")
    c.polygon([(7.1, 1.0), (13.2, 1.0), (13.2, 5.0), (7.1, 5.0)], fill="#EEF4F9", color=INK, width=1.2, layer=BACK)
    c.polygon([(7.5, 2.2), (8.9, 2.2), (8.9, 4.6), (7.5, 4.6)], fill="white", color=INK, width=1.4)
    c.segment((8.2, 2.2), (8.2, 4.6), color=INK, width=1.0)
    for y in (4.2, 3.4):
        photon(c, (9.05, y), (10.3, y - 0.6), 450, 1.7)
    sheet(c, 10.7, 1.4, 12.6, 4.0, paper=YELLOW)
    words(c, 10.15, 0.45, "cold and bright: 5 °C, yellow")
    words(c, 6.7, 5.35, "a sketch, not measured", color=GREY)


@figure("p9-01-summary-light-as-reagent", size=(FULL, 2.4), aspect="auto", kind="map",
        alt="Four cards in a row with arrows: colour, with 119,627 over the wavelength; taken, with one minus ten to the minus A; one star for each photon; and what then, with the ways out of an excited molecule.")
def summary(c):
    """P9, Chapter 1, fig:mea-summary."""
    page(c, FULL, 2.4)
    top = ("how large?", "taken?", "how many?", "and then?")
    text = (("119\\,627 over", "the wavelength", "in nm: kJ/mol"), ("$I_\\mathrm{a} =$", "$I_0(1-10^{-A})$", "first law"), ("one photon,", "one star", "second law"), ("shine, react", "or get warm", "the next chapters"))
    for k in range(4):
        x = 0.2 + 3.42 * k
        card(c, x, 0.7, x + 2.9, 5.3, color=(hue(450), "#A16207", STAR, DONE)[k], fill="#FCFCFD", width=1.4)
        words(c, x + 1.45, 4.85, "\\textbf{" + top[k] + "}")
        lines(c, x + 1.45, 2.4, text[k], pos="center")
        if k < 3:
            way(c, (x + 2.95, 3.0), (x + 3.38, 3.0), color=INK, width=1.5)
    for j, nm in enumerate((420, 530, 650)):
        photon(c, (0.75, 4.2 - 0.42 * j), (0.75 + 2.0 * 420 / nm, 4.2 - 0.42 * j), nm, 2.2)
    c.path([(4.35, 4.4), (4.35, 3.1), (5.8, 3.1), (5.8, 4.4)], color=INK, width=1.3)
    c.polygon([(4.35, 3.1), (5.8, 3.1), (5.8, 4.1), (4.35, 4.1)], fill="#F4E08A", color=None)
    photon(c, (3.8, 3.6), (4.9, 3.6), 450, 2.0)
    for j in range(3):
        ball(c, 7.75 + 0.75 * j, 3.7, 0.28, excited=j == 1)
    star(c, 11.92, 4.15, 0.2)
    way(c, (11.7, 3.95), (11.1, 3.2), color=GLOW, width=1.5)
    way(c, (11.92, 3.88), (11.92, 3.1), color=DONE, width=1.5)
    wavy(c, (12.15, 3.95), (12.75, 3.2), color=HEAT, amp=0.06, turns=3)


@figure("p9-01-check-hotter-lamp", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three lamps. A has four arrows of middle length. B has eight arrows of the same length. C has four arrows that are longer.")
def hotter(c):
    """P9, Chapter 1, fig:mea-check-lamp."""
    page(c, FULL, 1.9)
    for x, name, n, size, nm in ((0.5, "A", 4, 1.7, 600), (4.9, "B", 8, 1.7, 600), (9.3, "C", 4, 2.55, 400)):
        c.circle((x + 0.45, 2.5), 0.4, color=INK, fill=tint(hue(nm), 0.7), width=1.2)
        words(c, x + 0.45, 2.5, "\\textbf{" + name + "}")
        for k in range(n):
            y = 2.5 + (k - (n - 1) / 2) * 0.42
            photon(c, (x + 1.1, y), (x + 1.1 + size, y), nm, 1.8)
    words(c, 6.7, 0.35, "the length of an arrow is the energy of one photon", color=GREY)
