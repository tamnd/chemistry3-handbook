"""P10, Chapter 8: a leaf that draws itself, what a spot proves, and the chapter in four pictures."""

from _p10_inv import FILL, FULL, GREEN, GREY, HOT, INK, WATER, bold, card, figure, ion, leaf, math, page, wall, words

COLOURS = "real"
NO = "#B91C1C"


@figure("p10-08-black-where-it-decays", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three fields. First two green leaves of one plant, a young small one and an old large one. Then a cut through the pile in the dark: a leaf lies flat on a plate, and orange arrows go from the leaf into the plate. Then the picture: the young leaf is nearly black, the old one is grey, and in both the veins are darker than the rest.")
def black(c):
    """P10, Chapter 8, fig:inv-black."""
    page(c, FULL, 2.9)
    for x, w, head in ((0.08, 4.2, "two leaves"), (4.55, 4.2, "in the dark"), (9.02, 4.36, "the picture")):
        card(c, x, 0.08, x + w, 7.3, fill="white" if x != 4.55 else "#4B5563")
        words(c, x + w / 2, 6.9, bold(head), color="white" if x == 4.55 else INK)
    for x, colours in ((0.08, (("#8CC56D", "#2F6B2A"), ("#6A9E55", "#2F6B2A"))), (9.1, (("#3F3F46", "#09090B"), ("#C4C4C8", "#71717A")))):
        if x > 9:
            c.polygon([(9.14, 1.2), (13.26, 1.2), (13.26, 6.5), (9.14, 6.5)], fill="#F1F1EE", color=GREY, width=0.8, layer=FILL)
        leaf(c, x + 1.05, 2.6, 2.1, turn=95, fill=colours[0][0], vein=colours[0][1], edge=INK if x < 9 else GREY)
        leaf(c, x + 3.0, 1.85, 4.2, turn=88, fill=colours[1][0], vein=colours[1][1], wide=0.24, edge=INK if x < 9 else GREY)
        words(c, x + 1.05, 0.7, "young")
        words(c, x + 3.0, 0.7, "old")
    x0, x1 = 4.95, 8.35
    c.polygon([(x0, 2.0), (x1, 2.0), (x1, 2.7), (x0, 2.7)], fill="#F1F1EE", color=INK, width=1.0, layer=FILL)
    c.polygon([(x0 + 0.3, 3.7), (x1 - 0.3, 3.7), (x1 - 0.3, 4.05), (x0 + 0.3, 4.05)], fill="#8CC56D", color=INK, width=1.0, layer=FILL)
    for u in (5.55, 6.3, 6.5, 6.7, 6.9, 7.75):
        c.arrow((u, 3.65), (u, 2.72), color="#FDBA74", width=1.3)
        c.polygon([(u - 0.1, 2.5), (u + 0.1, 2.5), (u + 0.1, 2.7), (u - 0.1, 2.7)], fill="#18181B", color=None, layer=FILL)
    words(c, 6.65, 4.45, "slice of the leaf", color="white")
    words(c, 6.65, 1.55, "plate", color="white")
    words(c, 6.65, 5.4, "seen from the side", color="#E5E7EB")
    words(c, 6.65, 0.7, "hours or days", color="#E5E7EB")


@figure("p10-08-what-a-spot-proves", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A black spot in the middle and four fields with a question round it. Where do atoms decay? Yes, the spot shows it. How many? Yes, if half-life, time on the plate and seen share are known. Which element? Not by itself. Which molecule? No.")
def spot(c):
    """P10, Chapter 8, fig:inv-spot."""
    page(c, FULL, 2.9)
    for k, r in enumerate((0.95, 0.8, 0.65, 0.5)):
        c.circle((6.73, 3.7), r, fill=("#D4D4D8", "#A1A1AA", "#52525B", "#18181B")[k], color=None)
    fields = (((0.1, 3.95), "Where do atoms decay?", "yes", GREEN, ("The place of the spot", "is the place in the slice.")), ((7.9, 3.95), "How many decays?", "yes, with three numbers", GREEN, ("half-life, time on the plate,", "share that the plate sees")),
              ((0.1, 0.1), "Which element?", "not by itself", NO, ("It may be the daughter", "that speaks.")), ((7.9, 0.1), "Which molecule?", "no", NO, ("The atom may sit in", "another compound now.")))
    for (x, y), ask, answer, hue, text in fields:
        card(c, x, y, x + 5.45, y + 3.3, color=hue, width=1.4)
        words(c, x + 2.72, y + 2.85, bold(ask))
        words(c, x + 2.72, y + 2.1, bold(answer), color=hue)
        for j, s in enumerate(text):
            words(c, x + 2.72, y + 1.25 - 0.5 * j, s)


@figure("p10-08-summary-few-atoms", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="Four fields. 1: a wall with many hollows and two orange ions in them, more seats than guests. 2: a crystal of grey ions with one orange ion in it, the crowd takes it along. 3: three squares that shrink fast beside three green ones that hardly shrink, each step cleans and costs. 4: grey discs with one orange disc of five, the share tells the mass.")
def summary(c):
    """P10, Chapter 8, fig:inv-summary."""
    page(c, FULL, 2.8)
    texts = (("1  seats", "more seats", "than guests"), ("2  a carrier", "the crowd takes", "the trace along"), ("3  steps", "each step cleans,", "and each step costs"), ("4  dilution", "a crumb tells", "the whole mass"))
    for k, (head, a, b) in enumerate(texts):
        x = 0.08 + 3.35 * k
        card(c, x, 0.08, x + 3.25, 7.0)
        words(c, x + 1.62, 6.6, bold(head))
        words(c, x + 1.62, 1.1, a)
        words(c, x + 1.62, 0.6, b)
    x = 0.08
    c.polygon([(x + 0.25, 2.5), (x + 3.0, 2.5), (x + 3.0, 5.8), (x + 0.25, 5.8)], fill=WATER, color=None, layer=FILL)
    at = wall(c, x + 0.25, x + 3.0, 2.5, 5, depth=0.5)
    for n in (1, 3):
        ion(c, *at[n], r=0.165, hot=True)
    x = 3.43
    for i in range(6):
        for j in range(7):
            p = (x + 0.45 + 0.47 * i, 2.15 + 0.52 * j)
            if (i + j) % 2:
                c.polygon([(p[0] - 0.15, p[1]), (p[0], p[1] + 0.15), (p[0] + 0.15, p[1]), (p[0], p[1] - 0.15)], fill="#F2D675", color="#A16207", width=0.7)
            else:
                ion(c, *p, hot=(i, j) == (2, 4))
    x = 6.78
    for n in range(3):
        for y, share, hue in ((4.9, 0.9**n, GREEN), (2.9, 0.1**n, HOT)):
            s = 0.45 * math.sqrt(share)
            u = x + 0.6 + 1.02 * n
            c.polygon([(u - s, y - s), (u + s, y - s), (u + s, y + s), (u - s, y + s)], fill=hue, color=None, layer=FILL)
    x = 10.13
    for i in range(5):
        for j in range(6):
            ion(c, x + 0.5 + 0.56 * i, 2.35 + 0.6 * j, hot=(i + 2 * j) % 5 == 1)
